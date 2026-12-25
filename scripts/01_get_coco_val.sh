#!/usr/bin/env bash
# Step 1: download COCO val2017 (5,000 images) + labels using the official YOLOv9 helper.
# Data lands in ../datasets/coco relative to yolov9/, i.e. <repo>/datasets/coco.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/yolov9"

bash scripts/get_coco.sh --val 2>&1 | tee "$ROOT/logs/01_get_coco_val.log"

# --save-json needs the COCO annotation file for pycocotools. Fetch it if the helper did not.
ANN="$ROOT/datasets/coco/annotations/instances_val2017.json"
if [ ! -f "$ANN" ]; then
  echo "instances_val2017.json missing, downloading official annotations..."
  mkdir -p "$ROOT/datasets/coco"
  curl -fL -o "$ROOT/datasets/annotations_trainval2017.zip" \
    http://images.cocodataset.org/annotations/annotations_trainval2017.zip
  unzip -q -o "$ROOT/datasets/annotations_trainval2017.zip" -d "$ROOT/datasets/coco"
fi
ls "$ROOT/datasets/coco/images/val2017" | wc -l | tee -a "$ROOT/logs/01_get_coco_val.log"
