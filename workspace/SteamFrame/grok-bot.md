# Frame 上の Grok Bot

## 置き場所

- 本体: `~/.local/opt/grok-bot/Grok_Bot_0.68.1.AppImage` (AppImage)
- `~/.local/share/grok-bot/appimage` からこの AppImage にシンボリックリンクが張ってある.
- アプリが表示するバージョンは 0.70.2.
- ランチャー: `~/.local/share/applications/grok-bot.desktop` (タスクバーのピンも同じファイルを使う).

## 起動しなかった原因 (2026-12-28)

- 通常のアイコンから起動しても何も表示されなかった. 原因は `dlopen(): error loading libfuse.so.2`.
- SteamOS 0.5.12 には libfuse3 (`libfuse3.so.4`) しかなく, AppImage の起動に必要な FUSE2 がない.
- frame-tint とは関係ない.

## 修正 (2026-12-28)

- 修正前の `.desktop` を `~/grokbot-work/2026-12-28/grok-bot.desktop.before-fuse-fix` にバックアップした.
- `Exec` を次のように変えた. `APPIMAGE_EXTRACT_AND_RUN=1` で, FUSE を使わずに展開して起動する.

  ```
  Exec=env APPIMAGE_EXTRACT_AND_RUN=1 /home/steamos/.local/share/grok-bot/appimage %U
  ```

- デスクトップセッションで `gtk-launch` から起動し, GPU プロセスも含めて安定して動くことを確認した.
- 調査の途中で出た「GPU process isn't usable. Goodbye.」は, 調査用に 15 秒で打ち切ったテストが原因で, アプリ自体の問題ではない.
- 調査のために一時的に起動したプロセスがクラッシュして残り, 操作できないログイン画面のウィンドウとして表示されていた. このプロセスと `/tmp` の一時ファイルは片付けた.
- 修正後にユーザーが普通に操作・サインインできたかどうかの返事は, この記録には残っていない.

## 経緯

- 2026-10-08 の時点で `~/Downloads/grok-bot_0.66.0_amd64/` に deb があったが, Frame は aarch64 なので x86_64 用のパッケージはそのままでは動かない見込みだった. その後 AppImage 版が入っている.
