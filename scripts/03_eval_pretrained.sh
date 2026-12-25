#!/usr/bin/env bash
# Step 3: evaluate released weights on COCO val2017 (the paper's Table 1 setting) and parse the log.
# Usage: bash scripts/03_eval_pretrained.sh yolov9-c-converted.pt [yolov9-e-converted.pt ...]
# Env:   BATCH (default 32), DEVICE (default 0), IMG (default 640)
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BATCH="${BATCH:-32}"; DEVICE="${DEVICE:-0}"; IMG="${IMG:-640}"
[ $# -ge 1 ] || { echo "give at least one weight file from weights/"; exit 1; }
mkdir -p "$ROOT/logs" "$ROOT/results/metrics"

for W in "$@"; do
  NAME="${W%.pt}"; NAME="${NAME%-converted}"       # e.g. yolov9-c
  LOG="$ROOT/logs/03_eval_${NAME}.log"
  # converted weights (aux branch removed) use val.py; original dual-branch weights use val_dual.py
  if [[ "$W" == *converted* ]]; then SCRIPT=val.py; else SCRIPT=val_dual.py; fi
  ( cd "$ROOT/yolov9" && python "$SCRIPT" \
      --data data/coco.yaml --img "$IMG" --batch "$BATCH" --conf 0.001 --iou 0.7 \
      --device "$DEVICE" --weights "$ROOT/weights/$W" --save-json \
      --project "$ROOT/results/runs" --name "eval_${NAME}" --exist-ok ) 2>&1 | tee "$LOG"
  python "$ROOT/src/parse_results.py" "$LOG" --model "$NAME" \
      --out "$ROOT/results/metrics/${NAME}.json"
done
