cask "macres" do
  version "0.5.0"
  sha256 "15a2aca2c881e75a1f1aa6f12a9667c87ce4455d7de58fac2e3426b942c5a199"

  url "https://github.com/kireal/macres/releases/download/v#{version}/MacRes-apple-silicon.dmg"
  name "MacRes"
  desc "Pixel-art resource monitor for Apple silicon"
  homepage "https://github.com/kireal/macres"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on arch: :arm64
  depends_on macos: :ventura

  app "MacRes.app"
  binary "#{appdir}/MacRes.app/Contents/MacOS/MacRes", target: "macres"

  caveats <<~EOS
    MacRes is ad hoc signed and has no Apple notarization.
    If macOS prompts you, review the download and opening instructions at
    https://github.com/kireal/macres/blob/main/docs/Guide.md#check-your-download
  EOS
end
