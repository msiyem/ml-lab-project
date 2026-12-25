#!/usr/bin/env bash
# Step 4: fine-tune YOLOv9 on KITTI (our driving-domain experiment) with full training logs.
# Needs the ORIGINAL dual-branch weights (e.g. yolov9-c.pt), not the *-converted.pt ones.
# Env: MODEL (yolov9-c), WEIGHTS (weights/${MODEL}.pt), EPOCHS (30), BATCH (16), DEVICE (0), HYP (hyp.scratch-high.yaml)
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MODEL="${MODEL:-yolov9-c}"
WEIGHTS="${WEIGHTS:-$ROOT/weights/${MODEL}.pt}"
EPOCHS="${EPOCHS:-30}"; BATCH="${BATCH:-16}"; DEVICE="${DEVICE:-0}"; HYP="${HYP:-hyp.scratch-high.yaml}"
[ -f "$WEIGHTS" ] || { echo "missing $WEIGHTS - run: bash scripts/02_get_weights.sh ${MODEL}.pt"; exit 1; }
[ -d "$ROOT/datasets/kitti_yolo" ] || { echo "run src/kitti_to_yolo.py first"; exit 1; }
mkdir -p "$ROOT/logs"

cd "$ROOT/yolov9" && python train_dual.py \
  --workers 4 --device "$DEVICE" --batch "$BATCH" --epochs "$EPOCHS" --img 640 \
  --data "$ROOT/configs/kitti.yaml" --cfg "models/detect/${MODEL}.yaml" --weights "$WEIGHTS" \
  --hyp "$HYP" --min-items 0 --close-mosaic 5 \
  --project "$ROOT/results/runs" --name "kitti_${MODEL}_ft" --exist-ok \
  2>&1 | tee "$ROOT/logs/04_kitti_${MODEL}_ft.log"
