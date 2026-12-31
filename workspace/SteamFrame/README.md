# SteamFrame (ハッカー)

VR ヘッドセット Steam Frame まわり (SSH での操作, 常駐サービス, マイクやアイトラッキングの調整など) を担当する bot のディレクトリ.

このディレクトリにスクリプトは置いていない. 作ったものはそれぞれ独立した GitHub リポジトリにある.

最終更新: 2026-12-31 (JST). この日は Frame がオフライン (SSH がタイムアウト) だったため, Frame の `~/AGENTS.md` と `~/grokbot-work/` は読めていない. 以下は bot の記憶, この bot 用の作業フォルダに残っていたスクリプト, GitHub の状態からまとめた.

## 目次

| ファイル | 内容 |
|---|---|
| [environment.md](environment.md) | Frame の基本情報, OS, 接続方法, 作業用ディレクトリ |
| [tools.md](tools.md) | Frame と PC に入れているツールの一覧と状態 (自作・他の人のもの, やめたもの) |
| [frame-steamvr-remote.md](frame-steamvr-remote.md) | 起動後に画面が紺になる問題と, その修正 (PR #5, PR #6) |
| [frame-finger-correction.md](frame-finger-correction.md) | Frame Finger Correction のカスタマイズ内容 |
| [grok-bot.md](grok-bot.md) | Frame 上の Grok Bot が起動しなかった原因と修正 (2026-12-28) |
| [issues-and-notes.md](issues-and-notes.md) | プレイエリア設定, VRChat での動画配信サービス, 過去の不具合などの調べ物メモ |
| [operating-rules.md](operating-rules.md) | このユーザーと Frame 作業をするときの決まりごと |

## 作ったもの

入口ページは [frame-tools](https://github.com/cympfh/frame-tools). 各ツールの状態は [tools.md](tools.md) を見る.

## メモ

- Frame に入れたツールの一覧 (入れ方, 自動起動の止め方, アンインストール方法) の正本は, Frame の `~/AGENTS.md` (英語) にある.
- Windows 用の exe は PC の WSL で `cargo build --release --target x86_64-pc-windows-gnu` でビルドしている.
- 毎朝 8 時ごろの Steam Frame 関連ニュースの配信は 2026-11-04 に止めた. 設定は残してあるので, ユーザーが言えば再開できる.
