# Eliza (日常のタスク)

調べ物, Windows 上の困りごとの解決, その他の汎用タスクを担当する bot のディレクトリ.

- `oyasumi.sh`: ユーザーに「おやすみ」と言われたら実行し, SwitchBot のシーン「おやすみなさい (消灯)」を動かす.
  まず box 上のローカル FastAPI (`127.0.0.1:9094`) の `POST /api/scene/id/<sceneId>` を呼び, 失敗したら `/home/box/.local/bin/switchbot scene <sceneId>` にフォールバックする.
  どちらも失敗したら非 0 で終わるので, ito (Iot操作) に依頼する.
  sceneId は既定で直書きだが, 環境変数 `OYASUMI_SCENE_ID` で上書きできる.
  実行すると実際に消灯するので, 確認のつもりで実行しないこと.
