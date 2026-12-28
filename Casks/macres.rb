cask "macres" do
  version "0.4.0"
  sha256 "235b636c2873c880d59a95ea42898aa40fd566031bfdff5558c5a835b8fd3934"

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
