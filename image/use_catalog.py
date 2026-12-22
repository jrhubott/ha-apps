"""Make the server in the image read the private catalog instead of the official one.

    python use_catalog.py <index address with {channel}> <plugin domain>...

The address is fixed in the server's code. The plugins are added to the providers that "moved" to
the catalog: the server installs each of those by itself at its next start when it has settings
for it, so they survive the switch from being built in. Any line that is not exactly as expected
fails the build, instead of publishing an app that silently reads the wrong catalog.
"""

import importlib
import importlib.util
import re
import sys
from pathlib import Path

PACKAGE = "music_assistant.controllers.community_catalog"
OFFICIAL = 'INDEX_URL: Final = "https://catalog.music-assistant.io/v1/{channel}.json"\n'
MOVED = "MOVED_PROVIDER_DOMAINS: Final[frozenset[str]] = frozenset(\n    {"


def replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        sys.exit(f"{path} does not hold this exactly once, so the server changed:\n{old}")
    path.write_text(text.replace(old, new), encoding="utf-8")


def main() -> None:
    url, *domains = sys.argv[1:]
    if not re.fullmatch(r"https://[\w.-]+(/[\w.-]+)*/v1/\{channel\}\.json", url):
        sys.exit(f"{url} is not the https address of an index")
    if not domains or not all(re.fullmatch(r"[a-z][a-z0-9_]*", domain) for domain in domains):
        sys.exit(f"{domains} are not the domains of plugins")
    spec = importlib.util.find_spec("music_assistant")
    if spec is None or spec.origin is None:
        sys.exit("Music Assistant is not installed for this Python")
    folder = Path(spec.origin).parent / "controllers" / "community_catalog"
    replace(folder / "index.py", OFFICIAL, f'INDEX_URL: Final = "{url}"\n')
    names = "".join(f'"{domain}", ' for domain in domains)
    replace(folder / "constants.py", MOVED, MOVED + names)

    # what the server will use, not only what the files say
    used = importlib.import_module(f"{PACKAGE}.index").INDEX_URL
    moved = importlib.import_module(f"{PACKAGE}.constants").MOVED_PROVIDER_DOMAINS
    if used != url or not moved.issuperset(domains):
        sys.exit(f"The server still uses {used} and {sorted(moved)}")
    print(f"The server reads {url} and takes {', '.join(domains)} from it")


if __name__ == "__main__":
    main()
