# 調べ物と不具合のメモ

## 起動のたびにプレイエリアの設定を求められる (2026-12-15)

- 症状: Frame を起動するたびに, プレイエリアの設定をやり直すことになる.
- ユーザーの推測: Frame のカメラが部屋を追跡・認識できず, すぐに空間を見失っているのではないか.
- 2026-12-15 に調べたが, 起動のたびに毎回求められるという同じ症状の報告は見つからなかった. 近いものとして, トラッキングを失ったときや再ローカライズのときにプレイスペースがリセットされる報告があった (r/SteamFrame, FrameMover の README, Steam のバグ報告「XRService keyframe queue full」, Valve サポートの照明・反射についての助言).
- 原因は特定できていない. 次に症状が出たときに, Frame の XRService のトラッキングログを確認する案がある.

## VRChat で Netflix や Prime Video を見る (2026-12-22)

- ワールドの動画プレイヤーでは DRM に止められる.
- 代わりに, PC のブラウザでハードウェアアクセラレーションをオフにして (変更後にブラウザを再起動), SteamVR のデスクトップビュー, OVR Toolkit, XSOverlay のどれかで表示する.
- SteamVR, Frame, VRChat 向けの公式アプリはない. Quest には Prime Video アプリがある. Quest の Netflix アプリは 2024 年 7 月に終了した.
- Frame 単体で見る方法の候補: コーデックを入れた Chromium, Frame Cinema, frame-webapps.

## PC からストリーミング中にプレイスペースをずらすとオーバーレイがずれる (2026-10-18)

- PC から Frame にストリーミングしているとき, プレイスペースのオフセットを動かすと, Frame 上で動いているオーバーレイは一緒に動くが, PC からストリーミングされたオーバーレイと SteamVR のメニューバーは動かない. Frame だけで起きる Valve 側のバグ.
- ユーザーは回避策を入れず, SteamVR か Frame の更新を待つことにした. それまでの簡単な対処は, デスクトップビューの前にリセンターすること.

## そのほかの過去の対処

- Remote Play で Frame から mouse5080 のデスクトップを操作するとマウスがずれる (2026-10-06, 解決済み): DISPLAY2 のスケールを 150% から 100% にし, Steam の「テキストとアイコンをモニターの設定に合わせて拡大縮小する」をオフにした.
- PCVR ストリーミング中に音が突然消える (2026-09-29): 既知の問題. ストリーム中に Frame 側の PipeWire のリアルタイムスレッドが SIGKILL され, vrlink が再接続しない. 参考: https://github.com/Proxian/Frame-Stream-Audio-Fix . 確認は `journalctl --user -u pipewire | grep status=9/KILL`. 恒久的な対策は入れていない.
- SteamOS の更新後に音が出なくなったら, frame-mic-tuner の `~/.config/wireplumber/wireplumber.conf.d/90-frame-mic.conf` を消して Frame を再起動する (引き継ぎ資料より).
- マイク: Frame の内蔵マイクはこもって聞こえるので, VRChat で一人で話すときは DJI Mic Mini 2 を使っている.
- Kindle: Frame には Kindle の公式アプリがない. 2026-09-27 時点の候補は, ブラウザの Kindle Cloud Reader (https://read.amazon.co.jp), arm64-v8a の Android 版 Kindle APK の導入, Kindle for PC のストリーミング.
- 標準の仮想キーボードには Ctrl や Esc がないため, 英語の仮想キーボードを追加し, Bluetooth キーボードもペアリングしてある (2026-09-27).
