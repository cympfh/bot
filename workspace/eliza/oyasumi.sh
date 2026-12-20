#!/usr/bin/env bash
# 「おやすみ」と言われたときに SwitchBot のシーン「おやすみなさい (消灯)」を実行する.
# まず box 上のローカル FastAPI (127.0.0.1:9094) に POST し, 失敗したら switchbot CLI にフォールバックする.
# 実行すると実際に消灯するので, 動作確認で気軽に実行しないこと.
set -u

SCENE_ID="${OYASUMI_SCENE_ID:-T02-202303221439-36685972}"
API_BASE="${OYASUMI_API_BASE:-http://127.0.0.1:9094}"
SWITCHBOT_BIN="${SWITCHBOT_BIN:-/home/box/.local/bin/switchbot}"

if out="$(curl -fsS -m 15 -X POST "${API_BASE}/api/scene/id/${SCENE_ID}" 2>&1)"; then
  printf '%s\n' "$out"
  exit 0
fi

echo "local API (9094) failed: ${out}" >&2
echo "falling back to: ${SWITCHBOT_BIN} scene ${SCENE_ID}" >&2
if out="$("${SWITCHBOT_BIN}" scene "${SCENE_ID}" 2>&1)"; then
  printf '%s\n' "$out"
  exit 0
fi

echo "switchbot CLI failed: ${out}" >&2
echo "both methods failed; ask ito (Iot操作) to run the scene" >&2
exit 1
