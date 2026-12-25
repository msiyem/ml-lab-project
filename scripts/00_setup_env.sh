#!/usr/bin/env bash
# Step 0: clone the official YOLOv9 code, record its commit, install deps, log the environment.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/logs" "$ROOT/results"

if [ ! -d "$ROOT/yolov9" ]; then
  git clone https://github.com/WongKinYiu/yolov9.git "$ROOT/yolov9"
fi

# The third-party code is not committed to our repo; we record the exact commit instead.
git -C "$ROOT/yolov9" rev-parse HEAD | tee "$ROOT/results/yolov9_commit.txt"

pip install -r "$ROOT/yolov9/requirements.txt"
pip install -r "$ROOT/requirements.txt"

python "$ROOT/src/check_env.py" | tee "$ROOT/logs/00_env_check.log"
