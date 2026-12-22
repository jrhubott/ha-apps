"""Decide which channels need a new image and print the build matrix.

Each channel in channels.json builds the tips of a branch of the server and frontend forks:

- edge: the forks' `edge` branches (upstream dev/main plus the feature branches merged into them).
  Versions are the upstream nightly base plus the build time: 2.11.0.dev202611170630.
- stable: the forks' `stable` branches (upstream stable plus the same feature branches as edge). Versions are the
  latest upstream release plus the build time: 2.10.12.post202611170630. Not `.dev`: a stable
  server with a `.dev` version points its dashboards at the nightly web frontend.

The forks' nightly fork-sync run merges upstream into both branches.

A channel with "plugins": "catalog" in channels.json gets the plugins from the private community
catalog: its server reads catalog_url. It is not built, and the run fails, when that catalog does not
offer the plugins to this server. Any other channel has them built in, at its plugin_version (a tag).

A channel is built when its server, frontend or plugin commit differs from the last published build
(state.json), or when --force is given. A set of commits whose build failed (state.json "failed")
is not retried: the build runs hourly, so retrying would fail and email every hour. A new commit on
either branch, another plugin version, or --force, builds again.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# the commits a channel is built from
SOURCES = ("server_sha", "frontend_sha", "plugin_sha")


def api(path: str, raw: bool = False):
    req = urllib.request.Request(f"https://api.github.com{path}")
    req.add_header("Accept", "application/vnd.github.raw" if raw else "application/vnd.github+json")
    token = os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read().decode()
    return body if raw else json.loads(body)


def branch_sha(repo: str, branch: str) -> str | None:
    try:
        return api(f"/repos/{repo}/branches/{urllib.parse.quote(branch, safe='')}")["commit"]["sha"]
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise


def tag_sha(repo: str, tag: str) -> str:
    return api(f"/repos/{repo}/commits/{urllib.parse.quote(f'refs/tags/{tag}')}")["sha"]


def file_at(repo: str, ref: str, path: str) -> str:
    return api(f"/repos/{repo}/contents/{path}?ref={ref}", raw=True)


def upstream_nightly(repo: str) -> str | None:
    """Return upstream's newest nightly tag."""
    rels = [r for r in api(f"/repos/{repo}/releases?per_page=60") if not r["draft"]]
    rels.sort(key=lambda r: r["published_at"], reverse=True)
    return next((r["tag_name"] for r in rels if ".dev" in r["tag_name"]), None)


def upstream_release(repo: str) -> str | None:
    """Return upstream's latest stable release tag."""
    try:
        return api(f"/repos/{repo}/releases/latest")["tag_name"]
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise


def base_image_version(repo: str, sha: str, key: str) -> str:
    # since upstream #8910 the Dockerfile pins it; older commits name it in release.yml
    dockerfile = file_at(repo, sha, "Dockerfile")
    match = re.search(r"^ARG BASE_IMAGE_VERSION=(\S+)", dockerfile, re.MULTILINE)
    if match and match.group(1) != "latest":
        return match.group(1)
    workflow = file_at(repo, sha, ".github/workflows/release.yml")
    for name in (key, "STABLE"):
        match = re.search(rf'BASE_IMAGE_VERSION_{name}:\s*"([^"]+)"', workflow)
        if match:
            return match.group(1)
    raise SystemExit(f"No BASE_IMAGE_VERSION in {repo}@{sha} Dockerfile or release.yml")



def catalog_channel(version: str) -> str:
    """Return the catalog that a server of this version reads, as the server decides it."""
    return "nightly" if ".dev" in version else ".".join(version.split(".")[:2])


def catalog_problem(url: str, plugins: list[str], version: str) -> str:
    """Return why a server of this version would not get every plugin from the catalog, or ""."""
    channel = catalog_channel(version)
    address = url.format(channel=channel)
    try:
        with urllib.request.urlopen(address, timeout=30) as resp:
            index = json.load(resp)
    except (OSError, ValueError) as err:
        return f"could not read the catalog {address}: {err}"
    if index.get("schema") != 1 or index.get("channel") != channel:
        return f"{address} is not a catalog for {channel} that the server can read"
    for domain in plugins:
        entry = index["providers"].get(domain, {})
        if entry.get("status") != "listed" or not entry.get("latest"):
            return f"{address} does not offer {domain}"
    return ""


def same_sources(build: dict, item: dict) -> bool:
    return all(build.get(source) == item[source] for source in SOURCES)


def main() -> int:
    parser = argparse.ArgumentParser()
    cfg = json.loads((ROOT / "channels.json").read_text())
    parser.add_argument("--channel", default="all", choices=["all", *cfg["channels"]])
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    state_file = ROOT / "state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    server_fork, frontend_fork = cfg["server_fork"], cfg["frontend_fork"]
    built_at = f"{datetime.now(UTC):%Y%m%d%H%M}"
    bases: dict[str, str | None] = {}

    candidates: list[dict] = []
    for channel, meta in cfg["channels"].items():
        if args.channel not in ("all", channel):
            continue
        kind = meta["version_base"]
        if kind not in bases:
            if kind == "nightly":
                nightly = upstream_nightly(cfg["upstream_server"])
                bases[kind] = nightly.split(".dev")[0] if nightly else None
            else:
                bases[kind] = upstream_release(cfg["upstream_server"])
        base = bases[kind]
        server_sha = branch_sha(server_fork, meta["server_branch"])
        frontend_sha = branch_sha(frontend_fork, meta["frontend_branch"])
        if not (server_sha and frontend_sha and base):
            print(f"{channel}: a fork branch or the upstream {kind} version is missing")
            continue
        version = f"{base}.dev{built_at}" if kind == "nightly" else f"{base}.post{built_at}"
        in_catalog = meta.get("plugins") == "catalog"
        candidates.append(
            {
                "channel": channel,
                "tag": version,
                "upstream_release": base if kind == "release" else "",
                "server_branch": meta["server_branch"],
                "server_sha": server_sha,
                "frontend_branch": meta["frontend_branch"],
                "frontend_sha": frontend_sha,
                "frontend_version": version,
                "plugin_repo": cfg["plugin_repo"],
                "catalog_url": cfg["catalog_url"] if in_catalog else "",
                "catalog_plugins": " ".join(cfg["catalog_plugins"]) if in_catalog else "",
                "plugin_version": "catalog" if in_catalog else meta["plugin_version"],
                # nothing of the plugins is in the image, so their releases need no build
                "plugin_sha": (
                    "" if in_catalog else tag_sha(cfg["plugin_repo"], meta["plugin_version"])
                ),
            }
        )

    matrix: list[dict] = []
    problems: list[str] = []
    for item in candidates:
        channel = item["channel"]
        if args.channel not in ("all", channel):
            continue
        previous = state.get(channel)
        if previous and same_sources(previous, item) and not args.force:
            print(f"{channel}: {previous['version']} is current")
            continue
        failed = state.get("failed", {}).get(channel)
        if failed and same_sources(failed, item) and not args.force:
            print(f"{channel}: the build of these commits failed at {failed['at']}; "
                  "waiting for a new commit (or run with force)")
            continue
        meta = cfg["channels"][channel]
        version = item["tag"]
        if item["catalog_url"] and (
            problem := catalog_problem(cfg["catalog_url"], cfg["catalog_plugins"], version)
        ):
            # fails the run at its end, so that the other channel still gets built
            print(f"::error::{channel}: not built, {problem}")
            problems.append(channel)
            continue
        matrix.append(
            {
                **item,
                "version": version,
                "mass_version": item["tag"],
                "slug": meta["slug"],
                "name": meta["name"],
                "summary": meta["summary"],
                "base_image_version": base_image_version(
                    server_fork, item["server_sha"], meta["base_image_key"]
                ),
                "server_repo": server_fork,
                "frontend_repo": frontend_fork,
                "image": cfg["image"],
                # the CHANGELOG lists the commits since these; empty for a channel's first build
                "previous_server_sha": (previous or {}).get("server_sha", ""),
                "previous_frontend_sha": (previous or {}).get("frontend_sha", ""),
                "previous_plugin_sha": (previous or {}).get("plugin_sha", ""),
            }
        )
        print(f"{channel}: build {version} from {item['server_branch']}@{item['server_sha'][:9]}"
              f" + {item['frontend_branch']}@{item['frontend_sha'][:9]}"
              f" + plugins {item['plugin_version']} {item['plugin_sha'][:9]}")

    out = os.environ.get("GITHUB_OUTPUT")
    text = f"matrix={json.dumps(matrix)}\ncount={len(matrix)}\nproblems={','.join(problems)}\n"
    if out:
        with open(out, "a") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
