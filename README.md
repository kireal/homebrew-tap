# Homebrew tap

Install [MacRes](https://github.com/kireal/macres), a pixel-art resource monitor for Apple silicon Macs running macOS 13 or later.

```sh
brew install --cask kireal/tap/macres
open -a MacRes
```

Homebrew downloads the pinned disk image from [MacRes releases](https://github.com/kireal/macres/releases) and verifies its SHA-256 digest. You can [review the cask](Casks/macres.rb) before trusting it. MacRes is ad hoc signed and has no Apple notarization. If macOS shows a warning, [check the download and opening instructions](https://github.com/kireal/macres/blob/main/docs/Guide.md#check-your-download).

### Already installed manually?

Quit MacRes before switching. If a manual copy is in the destination folder, move it aside first. If you keep a separate copy in your own Applications folder, make sure you open the one you want. Your preferences live in `~/Library/Application Support/MacRes`.

### Upgrade

```sh
brew update
brew upgrade --cask kireal/tap/macres
```

### Uninstall

```sh
brew uninstall --cask kireal/tap/macres
```

Uninstalling leaves your settings in place.

## Update the cask

Maintainers can run these commands with Python 3, curl and an authenticated GitHub CLI after publishing a stable MacRes release.

```sh
python3 scripts/update-macres.py
git diff -- Casks/macres.rb
python3 scripts/update-macres.py --check
```

The script verifies the DMG against both GitHub’s asset digest and the release checksum file. It updates the version and SHA-256 locally. Review the diff, test a clean installation and an upgrade on an Apple silicon Mac, then commit and push the cask change.
