# Frame の環境と接続

## 基本情報

- 端末: Valve Steam Frame. CPU は aarch64 (ARM64). ホスト名 `frame`.
- ユーザー: `steamos`. Developer Mode がオンで, SSH で入れる.
- OS (2026-12-28 に確認): SteamOS VERSION_ID 0.5.12, BUILD_ID 20261214.6151335.
- 同じ日に, この SteamOS には libfuse3 (`libfuse3.so.4`) だけがあり, `libfuse.so.2` がないことを確認した. FUSE2 を使う AppImage は普通には起動しない ([grok-bot.md](grok-bot.md)).
- システム領域の読み取り専用は `sudo steamos-readonly disable` で解除してある (2026-09-27 ごろの記録). これまでのツール導入はユーザー領域だけで済ませている.

## 接続方法

- 接続元は個人 PC mouse5080 (Windows 11, WSL2 Ubuntu).
- この bot からは mouse5080 の WSL を経由して `ssh steamos@<FRAME_IP>` で入る. パスワードと IP アドレスはこの公開リポジトリに書かない.
- 鍵認証も使える. 鍵は mouse5080 の `C:/Users/cympf/.ssh/id_ed25519_frame` で, `-o IdentitiesOnly=yes` を付ける. 自動実行では `-o BatchMode=yes -o ConnectTimeout=10` を付けるとパスワード待ちで止まらない.
- mouse5080 の PowerShell は 5 系なので, `%USERPROFILE%` は展開されず, `&&` も使えない. スクリプトは `scp` で Frame の `/tmp` に送ってから実行すると確実.
- 2026-12-31 は mouse5080 の WSL からも Windows からも Frame への SSH と ping がタイムアウトした.

## Frame 上で知っておくこと

- SSH から GUI アプリを起動するときは, plasmashell のセッション環境変数をそろえる (`KDE_SESSION_VERSION=6`, `KDE_FULL_SESSION=true`, PATH に `/run/user/1000/nested_plasma/bin` を含める). そろっていないと `xdg-open` が無い `kfmclient` を呼んで失敗する.
- SteamVR の設定は `/opt/steamvr/bin/linuxarm64` の `vrcmd` (`LD_LIBRARY_PATH=.` を付ける) で, 再起動せずに読み書きできる. ユーザー設定のファイルは `~/.config/openvr/config/steamvr.vrsettings`. `camera/roomViewStyle=3` は半透明のパススルー.
- 作業メモは `~/grokbot-work/YYYY-MM-DD/` に置く (例: 設定ファイルのバックアップ, `LOG.md`).
