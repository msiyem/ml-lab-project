"""Parse a YOLOv9 val.py / val_dual.py log into a small JSON file.

Extracts
  * the 'all' row:   images, instances, P, R, mAP50, mAP50-95 (YOLO-style, from the model's own evaluator)
  * the pycocotools AP lines (AP @[IoU=0.50:0.95], AP50, AP75, APs/m/l), printed when --save-json is used
  * the 'Speed:' line (ms per image: pre-process / inference / NMS)

The pycocotools numbers are the ones comparable with the paper's Table 1.
"""
import argparse
import json
import re
import sys

ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
ALL_ROW = re.compile(
    r"^\s*all\s+(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)"
)
COCO_AP = re.compile(
    r"Average Precision\s+\(AP\)\s+@\[\s*IoU=([\d.:]+)\s*\|\s*area=\s*(\w+)\s*\|\s*maxDets=\s*(\d+)\s*\]\s*=\s*(-?[\d.]+)"
)
SPEED = re.compile(
    r"Speed:\s*([\d.]+)ms pre-process,\s*([\d.]+)ms inference,\s*([\d.]+)ms NMS"
)


def parse(text: str) -> dict:
    out = {}
    for raw in text.splitlines():
        line = ANSI.sub("", raw).replace("\r", "")
        m = ALL_ROW.match(line)
        if m:  # keep the last 'all' row if several are printed
            out.update(
                images=int(m.group(1)),
                instances=int(m.group(2)),
                precision=float(m.group(3)),
                recall=float(m.group(4)),
                map50=float(m.group(5)),
                map50_95=float(m.group(6)),
            )
        m = COCO_AP.search(line)
        if m:
            iou, area, maxdets, val = m.groups()
            if maxdets == "100":
                if iou == "0.50:0.95" and area == "all":
                    out["coco_ap"] = float(val)
                elif iou == "0.50" and area == "all":
                    out["coco_ap50"] = float(val)
                elif iou == "0.75" and area == "all":
                    out["coco_ap75"] = float(val)
                elif iou == "0.50:0.95" and area in ("small", "medium", "large"):
                    out[f"coco_ap_{area}"] = float(val)
        m = SPEED.search(line)
        if m:
            out["speed_ms"] = {
                "preprocess": float(m.group(1)),
                "inference": float(m.group(2)),
                "nms": float(m.group(3)),
            }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("log")
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    with open(args.log, errors="replace") as f:
        res = parse(f.read())
    if "map50_95" not in res:
        sys.exit(f"no 'all' result row found in {args.log}; did the evaluation finish?")
    res["model"] = args.model
    with open(args.out, "w") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
