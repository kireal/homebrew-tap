#!/usr/bin/env python3
"""Prepare a MacRes cask update from the latest stable GitHub release."""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = "kireal/macres"
CASK = Path(__file__).resolve().parents[1] / "Casks/macres.rb"
DMG = "MacRes-apple-silicon.dmg"


def run(*args):
    return subprocess.check_output(args, timeout=120)


def fetch(release, name):
    asset, = (a for a in release["assets"] if a["name"] == name)
    tag = release["tag_name"]
    url = f"https://github.com/{REPO}/releases/download/{tag}/{name}"
    if asset["browser_download_url"] != url or asset["state"] != "uploaded":
        raise SystemExit(f"Unexpected release asset for {name}")
    data = run("curl", "--proto", "=https", "--proto-redir", "=https",
               "--fail", "--silent", "--show-error", "--location", url)
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != asset["size"] or asset.get("digest") != f"sha256:{digest}":
        raise SystemExit(f"GitHub digest or size mismatch for {name}")
    return data


def main():
    if sys.argv[1:] not in ([], ["--check"]):
        raise SystemExit("Usage: python3 scripts/update-macres.py [--check]")
    release = json.loads(run("gh", "api", f"repos/{REPO}/releases/latest"))
    tag = release["tag_name"]
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag) or release["draft"] or release["prerelease"]:
        raise SystemExit("Expected a stable MacRes tag")
    version = tag[1:]
    manifest = fetch(release, "SHA256SUMS.txt").decode("ascii")
    hashes = [line.split()[0] for line in manifest.splitlines()
              if len(line.split()) == 2 and line.split()[1] == DMG]
    actual = hashlib.sha256(fetch(release, DMG)).hexdigest()
    if hashes != [actual]:
        raise SystemExit("Expected one matching DMG checksum in SHA256SUMS.txt")
    old = CASK.read_text(encoding="utf-8")
    pattern = r'^  version "([0-9]+\.[0-9]+\.[0-9]+)"\n  sha256 "([0-9a-f]{64})"$'
    current, = re.findall(pattern, old, re.MULTILINE)
    released = tuple(map(int, version.split(".")))
    if released < tuple(map(int, current[0].split("."))):
        raise SystemExit("Refusing to downgrade the cask")
    if current[0] == version and current[1] != actual:
        raise SystemExit("Published digest changed without a version bump")
    print(f"Verified {tag}  {actual}  {DMG}")
    if current == (version, actual):
        return
    if "--check" in sys.argv:
        raise SystemExit("Cask update needed")
    new = re.sub(pattern, f'  version "{version}"\n  sha256 "{actual}"', old, flags=re.MULTILINE)
    CASK.write_text(new, encoding="utf-8")
    print("Updated Casks/macres.rb. Review the diff and test the cask before committing.")


if __name__ == "__main__":
    main()
