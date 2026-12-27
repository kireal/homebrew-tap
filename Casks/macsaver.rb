cask "macsaver" do
  version "1.0.0"
  sha256 "5c3d7afca167b89a399d371092e467f4c760beca81c9867813abcbf224724314"

  url "https://github.com/kireal/macsaver/releases/download/v#{version}/MacSaver-apple-silicon.zip"
  name "MacSaver"
  desc "Generative screen saver with ten Metal scenes and a live gallery"
  homepage "https://github.com/kireal/macsaver"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on arch: :arm64
  depends_on macos: :ventura

  app "MacSaver/MacSaver.app"
  screen_saver "MacSaver/MacSaver.saver"

  caveats <<~EOS
    Run `open -a MacSaver` to preview the scenes.
    For automatic playback, choose MacSaver under Other in System Settings > Screen Saver.
    MacSaver is ad hoc signed and has no Apple notarization.
  EOS
end
