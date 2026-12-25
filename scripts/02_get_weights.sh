#!/usr/bin/env bash
# Step 2: download the authors' released weights into <repo>/weights.
# Usage: bash scripts/02_get_weights.sh [file1.pt file2.pt ...]
# File names follow the authors' GitHub release; if one fails, open
#   https://github.com/WongKinYiu/yolov9/releases
# and fix the name (or set WEIGHT_URL_BASE).
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BASE="${WEIGHT_URL_BASE:-https://github.com/WongKinYiu/yolov9/releases/download/v0.1}"
mkdir -p "$ROOT/weights"

FILES=("$@")
if [ ${#FILES[@]} -eq 0 ]; then
  FILES=(yolov9-c-converted.pt yolov9-e-converted.pt yolov9-s-converted.pt yolov9-m-converted.pt)
fi

for f in "${FILES[@]}"; do
  if [ -f "$ROOT/weights/$f" ]; then echo "have $f"; continue; fi
  if curl -fL -o "$ROOT/weights/$f" "$BASE/$f"; then
    echo "OK   $f"
  else
    rm -f "$ROOT/weights/$f"
    echo "FAIL $f  (check the Releases page for the exact file name)"
  fi
done
ls -lh "$ROOT/weights" | tee "$ROOT/logs/02_weights.log"
