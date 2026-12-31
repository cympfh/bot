# ツール一覧と状態

2026-12-31 時点のまとめ. Frame がオフラインだったので, 実機の状態は確認していない. 正本は Frame の `~/AGENTS.md`.

## 自作ツール

| リポジトリ | 動く場所 | 状態と内容 |
|---|---|---|
| [frame-steamvr-remote](https://github.com/cympfh/frame-steamvr-remote) | Frame + Windows | 使用中. Frame の SteamVR ダッシュボードのパネル「SteamVR リモート」から, PC の SteamVR を終了・再起動する. PC 側はトレイ常駐. 5 秒以内に 2 回押したときだけ効く. 動画配信の機能 (PR #1, #3) は 2026-11-07 に PR #4 でリバートした. 詳細は [frame-steamvr-remote.md](frame-steamvr-remote.md) |
| [frame-video-player](https://github.com/cympfh/frame-video-player) | Frame | 停止中. 重くて Frame が落ちるかもしれないため, ユーザーが止めるよう頼んだ. 自動起動はオフ. リポジトリは 2026-11-07 にアーカイブ済み (公開のまま読み取り専用). 起動しない |
| [vrc-companion](https://github.com/cympfh/vrc-companion) | Windows + SteamVR オーバーレイ | VRChat の補助. 音声の書き起こしと Eliza の返答をオーバーレイに出す. 2026-11-19 に mouse5080 の古い vrc-companion を削除し, 音声入力は voxtype (`C:\Users\cympf\apps\voxtype\voxtype.exe`) だけになった |
| [vrc-wrist-notifier](https://github.com/cympfh/vrc-wrist-notifier) | Windows | 使用中. mouse5080 のトレイアプリで, VRChat の参加・退出・招待などを PC 側の SteamVR オーバーレイに通知する. Frame 側と UDP 連携は 2026-10-19 に外した |
| [frame-doctor](https://github.com/cympfh/frame-doctor) | Frame | 温度・電池・空き容量・SteamVR・ツールの状態を 1 コマンドで見る. 読むだけで何も変えない |
| [frame-shot-sync](https://github.com/cympfh/frame-shot-sync) | Windows (PowerShell) | Frame のスクリーンショットを PC の `Pictures\Steam Frame\YYYY-MM` にコピーする. 手動で起動 |
| [frame-gaze-gestures](https://github.com/cympfh/frame-gaze-gestures) | Frame | 目の動きで VRChat の OSC やコマンドを動かす. frameeyeosc の状態を読むので, frameeyeosc を削除した今は動かない. 自動起動はオフ |
| [frame-vitals-osc](https://github.com/cympfh/frame-vitals-osc) | Frame | 電池・温度・充電状態を OSC で VRChat に送る. 入れてあるが自動起動はオフ |
| [frame-care](https://github.com/cympfh/frame-care) | Frame | やめた. 2026-10-21 にユーザーの依頼で Frame からアンインストールした |

## 他の人のツール

| ツール | 状態と内容 |
|---|---|
| [FrameMover](https://github.com/NotZoeyDev/FrameMover) | 使用中. プレイスペースの移動に使う. UI は日本語. OVR Advanced Settings はもう使っていない |
| [Frame Finger Correction](https://github.com/cympfh/frame-finger-correction) (wassan0330/frame-finger-correction のフォーク) | 使用中. 2026-11-21 から導入・カスタマイズ. 詳細は [frame-finger-correction.md](frame-finger-correction.md) |
| [Full Keyboard](https://github.com/TaiKeid/steam-frame-full-keyboard) | 使用中. 2026-12-07 に導入 (導入時 0.20.0). 英語と日本語. 置き場所は `~/.local/share/framekeyboard/current`, 実行ファイルは `~/.local/bin/framekeyboard`, 設定は `~/.config/framekeyboard/config.json` (`"dictation": "device"`), Steam 用のドロップインは `~/.config/systemd/user/steam.service.d/50-framekeyboard-stream.conf`. 標準キーボードの代わりになり, Chromium など Frame 上のアプリと, Steam Remote Play のウィンドウでのデスクトップ配信で入力できる. SteamVR Link の VR 配信中の PC デスクトップでは効かない (作者によると PC 側のブリッジが要る) |
| [frame-mic-tuner](https://github.com/sasaken1102r/frame-mic-tuner) (sasaken さん作) | 残してある. 2026-12-07 の整理の時点では使っていなかったが, 消さずに残した. マイクのエコーキャンセルの切り替えは, `wpctl` ではなくこのツールのパネルで行う |
| [frame-tint](https://github.com/ugurcansakizli/frame-tint) | 入れてあるが使っていない. 2026-12-28 に導入. モノクロのパススルーに AI で色を付ける実験的なツール. `~/.local/share/frametint` に入り, Vulkan で GPU 合成し, SteamVR に `driver_frametint.so` を登録する. 設定用の Web UI はポート 8000. アンインストールは `bash ~/src/frame-tint/uninstall.sh`. 導入前の SteamVR 設定のバックアップは `~/grokbot-work/2026-12-28/steamvr.vrsettings.before-frame-tint`. Frame 単体では約 2 FPS しか出ず, ユーザーが酔ったため使い物にならないと判断した. 起動しなければ害はないので, 入れたままにしておくとユーザーが決めた. 推論は Frame の GPU で動く. PC の CUDA に推論を任せる機能もあるが, 試していない |
| Grok Bot | Frame 上のアプリ. [grok-bot.md](grok-bot.md) |

## 2026-12-07 に削除したもの

ユーザーが使っていなかったので, バックアップを取らずに完全に削除した.

- AUX ショートカット (frame-aux-shortcuts とそのパネル)
- 性能オーバーレイ (frame-perf-overlay)
- frameeyeosc (アイトラッキングを VRChat に OSC で送る) と付属の eyecam

`/home/.eyecam/` は消さずに残してある.

## 参考にしているもの

- sasaken1102r さんの GitHub リポジトリ (https://github.com/sasaken1102r) は, Frame に入れるツールや新しいツールを作るときの参考になる.
- sasaken さんのアプリの公式インストーラ: `curl -fsSL https://frame.sasaken1102s.net | sh -s -- <install|uninstall> <app>`. 2026-12-07 以降, 残っているのは frame-mic-tuner (mic) だけ.
