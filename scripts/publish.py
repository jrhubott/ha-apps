"""Write the Home Assistant app folder of each channel whose image was just pushed.

Reads one result JSON per built channel (the build matrix entry) from the directory given, renders
template/ into <slug>/, adds a CHANGELOG entry and records the build in state.json.

The optional third argument is the build matrix as JSON. A channel in it without a result failed;
its commits are recorded under state.json "failed" so the hourly build doesn't retry them.
"""

from __future__ import annotations

import json
import shutil
import sys
import urllib.error
from datetime import UTC, datetime
from pathlib import Path

from resolve import SOURCES, api

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "template"
# a nightly upstream merge can bring in dozens of commits; the rest are behind the compare link
MAX_LISTED_COMMITS = 40
API_ERRORS = (urllib.error.URLError, TimeoutError, ValueError)


def compare(repo: str, base: str, head: str) -> list[dict]:
    """Return the commits that head has and base does not, oldest first, without merges."""
    commits: list[dict] = []
    page = 1
    while True:
        data = api(f"/repos/{repo}/compare/{base}...{head}?per_page=100&page={page}")
        commits += data["commits"]
        if not data["commits"] or len(commits) >= data["total_commits"]:
            break
        page += 1
    # merges (upstream syncs, "Merge branch ... into edge") only repeat the commits they bring in
    return [c for c in commits if len(c["parents"]) < 2]


def compare_url(repo: str, base: str, head: str) -> str:
    return f"https://github.com/{repo}/compare/{base[:12]}...{head[:12]}"


def commit_list(
    label: str, commits: list[dict], repo: str, url: str = "", limit: int | None = None
) -> str:
    """Return a CHANGELOG list of commits, newest first, linked to repo; "" without commits."""
    if not commits:
        return ""
    noun = "commit" if len(commits) == 1 else "commits"
    link = f" ([compare]({url}))" if url else ""
    lines = [f"\n#### {label}: {len(commits)} {noun}{link}\n"]
    for commit in list(reversed(commits))[:limit]:
        subject = commit["commit"]["message"].splitlines()[0].strip()
        sha = commit["sha"]
        lines.append(f"- {subject} ([{sha[:7]}](https://github.com/{repo}/commit/{sha}))")
    if limit and len(commits) > limit:
        lines.append("- …and more, see the compare link")
    return "\n".join(lines) + "\n"


def change_sections(cfg: dict, build: dict) -> str:
    """Return the CHANGELOG sections with the forks' own changes and upstream's since the last build.

    A commit is upstream's when upstream's branch contains it, whoever wrote it.
    """
    meta = cfg["channels"][build["channel"]]
    mine = upstream = unsplit = ""
    problems: list[str] = []
    compared = False
    for label, kind in (("Server", "server"), ("Frontend", "frontend")):
        repo = build[f"{kind}_repo"]
        base, head = build.get(f"previous_{kind}_sha", ""), build[f"{kind}_sha"]
        if not base:
            continue  # the channel's first build has nothing to compare with
        if base == head:
            compared = True
            continue
        url = compare_url(repo, base, head)
        try:
            new = compare(repo, base, head)
        except API_ERRORS as err:
            print(f"{repo}: could not list the commits {base[:9]}...{head[:9]}: {err}")
            problems.append(f"The {kind} commits could not be listed, see the [compare]({url}) link.")
            continue
        upstream_repo = cfg[f"upstream_{kind}"]
        owner, branch = upstream_repo.split("/")[0], meta[f"upstream_{kind}_branch"]
        try:
            own = {c["sha"] for c in compare(repo, f"{owner}:{branch}", head)}
        except API_ERRORS as err:
            print(f"{repo}: could not compare {head[:9]} with {owner}:{branch}: {err}")
            problems.append(f"The {kind} commits could not be split into mine and upstream's.")
            unsplit += commit_list(label, new, repo, url, MAX_LISTED_COMMITS)
            continue
        compared = True
        mine += commit_list(label, [c for c in new if c["sha"] in own], repo)
        upstream += commit_list(
            label, [c for c in new if c["sha"] not in own], upstream_repo, url, MAX_LISTED_COMMITS
        )
    # only a channel with built-in plugins has these; upstream has no part in their repository
    base, head = build.get("previous_plugin_sha", ""), build["plugin_sha"]
    if base and head and base != head:
        repo = build["plugin_repo"]
        url = compare_url(repo, base, head)
        try:
            mine += commit_list("Plugins", compare(repo, base, head), repo, url)
        except API_ERRORS as err:
            print(f"{repo}: could not list the commits {base[:9]}...{head[:9]}: {err}")
            problems.append(f"The plugin commits could not be listed, see the [compare]({url}) link.")
    # with a problem, an empty section may be wrong, so it does not say that there is nothing
    empty = "\nSee the note below.\n" if problems else "\nNone in this build.\n"
    release = build.get("upstream_release")
    notes = (
        f"\nUpstream release notes: https://github.com/{cfg['upstream_server']}/releases/tag/"
        f"{release}\n"
        if release
        else ""
    )
    if compared or mine:
        text = f"\n### My changes\n{mine or empty}\n### Upstream changes\n{notes}{upstream or empty}"
    else:
        text = notes
    if problems:
        text += "\n### Other changes\n\n" + "\n\n".join(problems) + "\n" + unsplit
    return text


def render_app(cfg: dict, build: dict, repo: str) -> Path:
    meta = cfg["channels"][build["channel"]]
    app = ROOT / meta["slug"]
    app.mkdir(exist_ok=True)
    for item in TEMPLATE.iterdir():
        if item.suffix == ".tmpl":
            continue
        target = app / item.name
        if item.is_dir():
            shutil.copytree(item, target, dirs_exist_ok=True)
        else:
            shutil.copy2(item, target)
    config = (TEMPLATE / "config.yaml.tmpl").read_text().format(
        name=meta["name"],
        version=build["version"],
        slug=meta["slug"],
        # "stable" is the default stage, and the app linter rejects a repeated default
        stage_line="" if meta["stage"] == "stable" else f"stage: {meta['stage']}\n",
        image=build["image"],
        server_fork=build["server_repo"],
        server_ref=build["server_branch"],
        summary=meta["summary"],
        repo=repo,
    )
    (app / "config.yaml").write_text(config)
    # DOCS.md has JSON braces in it, so it uses @KEY@ placeholders instead of str.format
    docs = (TEMPLATE / "DOCS.md.tmpl").read_text()
    plugins = "catalog" if meta.get("plugins") == "catalog" else "built-in"
    for key, value in {
        "NAME": meta["name"],
        "SUMMARY": meta["summary"],
        "BRANCH": meta["server_branch"],
        "SOURCE": meta["source"],
        "DATA_NOTE": meta["data_note"],
        "PLUGINS": (TEMPLATE / f"plugins-{plugins}.md.tmpl").read_text().strip(),
    }.items():
        docs = docs.replace(f"@{key}@", value)
    (app / "DOCS.md").write_text(docs)

    changelog = app / "CHANGELOG.md"
    old = changelog.read_text() if changelog.exists() else "# Changelog\n"
    header, _, rest = old.partition("\n")
    entry = (
        f"\n## {build['version']}\n\n"
        f"Built {datetime.now(UTC):%Y-%m-%d %H:%M} UTC from:\n\n"
        f"- server [`{build['server_branch']}`](https://github.com/{build['server_repo']}/tree/"
        f"{build['server_sha']}) ({build['server_sha'][:9]})\n"
        f"- frontend [`{build['frontend_branch']}`](https://github.com/{build['frontend_repo']}/tree/"
        f"{build['frontend_sha']}) ({build['frontend_sha'][:9]})\n"
    )
    if build["plugin_sha"]:
        entry += (
            f"- plugins [`{build['plugin_version']}`](https://github.com/"
            f"{build['plugin_repo']}/tree/{build['plugin_sha']}) ({build['plugin_sha'][:9]})\n"
        )
    elif build.get("previous_plugin_sha"):
        entry += (
            "\nThe plugins are no longer built in. The app installs each one that is set up from the "
            "Marketplace\nby itself when it starts, and keeps its settings. That needs a connection "
            "to the internet.\n"
        )
    entry += change_sections(cfg, build)
    changelog.write_text(header + "\n" + entry + rest)
    return app


def main(results_dir: str, repo: str, attempted_json: str = "[]") -> int:
    cfg = json.loads((ROOT / "channels.json").read_text())
    state_file = ROOT / "state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    builds = [json.loads(p.read_text()) for p in sorted(Path(results_dir).glob("**/*.json"))]
    built = {build["channel"] for build in builds}
    failed = state.setdefault("failed", {})
    for item in json.loads(attempted_json or "[]"):
        if item["channel"] not in built:
            failed[item["channel"]] = {
                **{source: item[source] for source in SOURCES},
                "at": f"{datetime.now(UTC):%Y-%m-%d %H:%M} UTC",
            }
            print(f"{item['channel']}: build failed; not retrying these commits")
    for build in builds:
        failed.pop(build["channel"], None)
        app = render_app(cfg, build, repo)
        state[build["channel"]] = {
            "version": build["version"],
            "tag": build["tag"],
            **{source: build[source] for source in SOURCES},
        }
        print(f"{build['channel']}: {app.name} is now {build['version']}")
    if not failed:
        del state["failed"]
    state_file.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
