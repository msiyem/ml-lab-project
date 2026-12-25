#!/usr/bin/env bash
# Step 5 (optional): small version of the paper's central claim - does PGI help?
# Trains GELAN-C (no PGI, train.py) and YOLOv9-C (GELAN + PGI, train_dual.py) from scratch on KITTI
# with identical settings. One seed on a small dataset: treat differences below ~1 AP as noise.
# Env: EPOCHS (50), BATCH (16), DEVICE (0), SEED handled by repo default (0)
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
EPOCHS="${EPOCHS:-50}"; BATCH="${BATCH:-16}"; DEVICE="${DEVICE:-0}"
mkdir -p "$ROOT/logs"
COMMON=(--workers 4 --device "$DEVICE" --batch "$BATCH" --epochs "$EPOCHS" --img 640
        --data "$ROOT/configs/kitti.yaml" --weights '' --hyp hyp.scratch-high.yaml
        --min-items 0 --close-mosaic 5 --project "$ROOT/results/runs" --exist-ok)

cd "$ROOT/yolov9" || exit 1
python train.py      "${COMMON[@]}" --cfg models/detect/gelan-c.yaml  --name kitti_gelan-c_scratch \
  2>&1 | tee "$ROOT/logs/05_kitti_gelan-c_scratch.log"
python train_dual.py "${COMMON[@]}" --cfg models/detect/yolov9-c.yaml --name kitti_yolov9-c_scratch \
  2>&1 | tee "$ROOT/logs/05_kitti_yolov9-c_scratch.log"
