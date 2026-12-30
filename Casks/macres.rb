cask "macres" do
  version "0.6.2"
  sha256 "169d97e5a4c0c8ac23dfaf1e6fdc2a274661492ac04e6e10f7a7aef6eb0e631b"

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
