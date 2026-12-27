"""Verify and pin a Homebrew cask to a stable GitHub release."""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


def run(*args):
    return subprocess.check_output(args, timeout=120)


def fetch(repo, release, name):
    asset, = (a for a in release["assets"] if a["name"] == name)
    tag = release["tag_name"]
    url = f"https://github.com/{repo}/releases/download/{tag}/{name}"
    if asset["browser_download_url"] != url or asset["state"] != "uploaded":
        raise SystemExit(f"Unexpected release asset for {name}")
    data = run("curl", "--proto", "=https", "--proto-redir", "=https",
               "--fail", "--silent", "--show-error", "--location", url)
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != asset["size"] or asset.get("digest") != f"sha256:{digest}":
        raise SystemExit(f"GitHub digest or size mismatch for {name}")
    return data


def update(token, artifact):
    repo = f"kireal/{token}"
    cask = Path(__file__).resolve().parents[1] / "Casks" / f"{token}.rb"
    if sys.argv[1:] not in ([], ["--check"]):
        raise SystemExit(f"Usage: python3 scripts/update-{token}.py [--check]")
    release = json.loads(run("gh", "api", f"repos/{repo}/releases/latest"))
    tag = release["tag_name"]
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag) or release["draft"] or release["prerelease"]:
        raise SystemExit("Expected a stable release tag")
    version = tag[1:]
    manifest = fetch(repo, release, "SHA256SUMS.txt").decode("ascii")
    hashes = [line.split()[0] for line in manifest.splitlines()
              if len(line.split()) == 2 and line.split()[1] == artifact]
    actual = hashlib.sha256(fetch(repo, release, artifact)).hexdigest()
    if hashes != [actual]:
        raise SystemExit("Expected one matching artifact checksum in SHA256SUMS.txt")
    old = cask.read_text(encoding="utf-8")
    pattern = r'^  version "([0-9]+\.[0-9]+\.[0-9]+)"\n  sha256 "([0-9a-f]{64})"$'
    current, = re.findall(pattern, old, re.MULTILINE)
    released = tuple(map(int, version.split(".")))
    if released < tuple(map(int, current[0].split("."))):
        raise SystemExit("Refusing to downgrade the cask")
    if current[0] == version and current[1] != actual:
        raise SystemExit("Published digest changed without a version bump")
    print(f"Verified {tag}  {actual}  {artifact}")
    if current == (version, actual):
        return
    if "--check" in sys.argv:
        raise SystemExit("Cask update needed")
    new = re.sub(pattern, f'  version "{version}"\n  sha256 "{actual}"', old, flags=re.MULTILINE)
    cask.write_text(new, encoding="utf-8")
    print(f"Updated Casks/{token}.rb. Review the diff and test the cask before committing.")
