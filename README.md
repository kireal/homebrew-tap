# Homebrew tap

Both apps run on Apple silicon Macs with macOS 13 or later. Install either one directly with its full cask name. Homebrew checks the release download against its pinned SHA-256 digest.

## MacSaver

[MacSaver](https://github.com/kireal/macsaver) includes ten generative screen savers and a live gallery. [Review the cask](Casks/macsaver.rb).

```sh
brew install --cask kireal/tap/macsaver
open -a MacSaver
```

This installs the app in `/Applications` and the screen saver in `~/Library/Screen Savers` by default. Press **Return** in the gallery to preview it. For automatic playback, choose **MacSaver** under **Other** in System Settings → Screen Saver. Homebrew leaves your current selection unchanged.

The download is ad hoc signed and has no Apple notarization. See the [MacSaver guide](https://github.com/kireal/macsaver#install-with-homebrew) if you already installed it manually or want to build from source.

### Upgrade

```sh
brew update
brew upgrade --cask kireal/tap/macsaver
```

### Uninstall

Choose another screen saver and quit MacSaver first. This removes both bundles and keeps your preferences.

```sh
brew uninstall --cask kireal/tap/macsaver
```

## MacRes

Install [MacRes](https://github.com/kireal/macres), a pixel-art resource monitor for Apple silicon Macs running macOS 13 or later.

```sh
brew install --cask kireal/tap/macres
open -a MacRes
macres --version
```

Homebrew downloads the pinned disk image from [MacRes releases](https://github.com/kireal/macres/releases) and verifies its SHA-256 digest. You can [review the cask](Casks/macres.rb) before trusting it. MacRes is ad hoc signed and has no Apple notarization. If macOS shows a warning, [check the download and opening instructions](https://github.com/kireal/macres/blob/main/docs/Guide.md#check-your-download).

The cask [links the CLI from the app bundle](https://docs.brew.sh/Cask-Cookbook#stanza-binary). Open the app to begin recording. After a few samples, run the following queries.

```sh
macres swarm now
macres swarm load --since 15m --json
macres swarm report --since 7d --by day
```

The [Swarm CLI guide](https://github.com/kireal/macres/blob/main/docs/CLI.md) covers machine selection, storage and process history. Saving sampled process names and monitoring hosts outside the Swarm view are opt-in.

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

Homebrew removes the app and the CLI link. It preserves saved hosts, preferences and recorded history. To erase recorded sessions, choose **Settings → History → Clear history** before uninstalling.

## Update a cask

After publishing a stable release, use Python 3, curl and an authenticated GitHub CLI. For MacSaver, run the following commands.

```sh
python3 scripts/update-macsaver.py
git diff -- Casks/macsaver.rb
python3 scripts/update-macsaver.py --check
```

For MacRes, use `scripts/update-macres.py` and `Casks/macres.rb` instead. Both scripts verify the download against GitHub’s asset digest and the release checksum file. They update the version and SHA-256 locally. Review the diff, test a clean installation and an upgrade on an Apple silicon Mac, then commit and push the cask change.
