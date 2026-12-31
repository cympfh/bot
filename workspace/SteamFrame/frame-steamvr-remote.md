# frame-steamvr-remote と, 起動後に画面が紺になる問題

リポジトリ: https://github.com/cympfh/frame-steamvr-remote

## 症状

Frame の起動や再起動のあと, 画面が紺のまま操作できなくなることがある. SteamVR がダッシュボード UI が落ちたと警告する状態.

## 原因は時期によって違う

- 2026-11-06 と 2026-11-07 の事例は, vrwebhelper のクラッシュだった (vrcompositor の `WaitForPendingPresent: failed` を伴うことが多い). Frame 上で steamos として `systemctl --user restart steamvr.service` を実行すると直った. 再起動は要らない. この操作も SteamVR の再起動なので, ユーザーの OK を取ってから行う.
- 2026-11-26 から 2026-12-07 の事例は, frame-steamvr-remote が原因だった. 2026-12-07 11:39 の起動で調べた流れは次のとおり.
  1. Valve の `gamescope-session.service` (TimeoutStartSec=5) がタイムアウトし, 依存している `steamvr.service` の起動に失敗した.
  2. `frame-steamvr-remote-overlay.service` は `After=steamvr.service` だけで, 同じ秒に起動した.
  3. パネルの OpenVR クライアントが自分で vrserver を起動し, その vrserver は失敗した Xwayland のディスプレイに結びついた.
  4. vrwebhelper が起動できず, ダッシュボード UI が出なかった.
  5. そのあと Valve 側の 2 回目の起動で gamescope と steamvr.service が立ち上がっても, 古い vrserver が残ったままだった.
- Full Keyboard はこの問題に関係していない (自動起動はオフで, 配信の制御は steam.service だけに触れる).

## 修正 (PR #5)

- PR #5 「起動時にパネルが vrserver を立ち上げて画面が紺になるのを防ぐ」: https://github.com/cympfh/frame-steamvr-remote/pull/5
- 内容: パネルは SteamVR が本当に起動するまで待ち (`pgrep -x vrwebhelper`), 自分では SteamVR を起動しない. frametop が ValveSoftware/SteamVR-for-Linux#3072 で取ったのと同じ考え方.
- Frame に入れたあと, ユーザーが意図的に 2 回再起動し, どちらも正常に起動することを確認した.
- マージ済み (2026-12-07, 1636ca4, 0.2.3).

## 追加の安全策 (PR #6)

- PR #6 「パネルが SteamVR や Frame の起動を待たせない」: https://github.com/cympfh/frame-steamvr-remote/pull/6
- 方針: パネルを動かし続けることより, Frame の OS と SteamVR の起動を守ることを優先する. パネルが終了しても, SteamVR と Frame の OS には影響させない.
- 内容:
  - 待ち時間の上限は 60 秒 (90 秒ではない). 待ちは開始からの期限で打ち切る.
  - `TimeoutStartSec=120` にして, 待っている途中で systemd に止められないように余裕を持たせた.
  - `StartLimitIntervalSec=600`, `StartLimitBurst=5` で, 失敗が続いたら諦める.
  - `Requisite=steamvr.service` を付け, `Before=` / `RequiredBy=` / `Requires=` は付けない.
- 状態: Frame には入れてある. レビュー担当の Ramanujan が承認済み. ユーザーの実機での確認を待ってからマージする決まりなので, まだマージしていない (2026-12-31 に GitHub で OPEN のままなのを確認した).
