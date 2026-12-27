cask "macres" do
  version "0.3.0"
  sha256 "0fd5a5646c6c76e5c93aa37ba4baf4a19a57460ca6b1b532341ceecaf145d286"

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

  caveats <<~EOS
    MacRes is ad hoc signed and has no Apple notarization.
    If macOS prompts you, review the download and opening instructions at
    https://github.com/kireal/macres/blob/main/docs/Guide.md#check-your-download
  EOS
end
