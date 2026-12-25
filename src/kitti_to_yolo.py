"""Convert the KITTI 2D object-detection training set to YOLO format.

Expected input (from the KITTI website, or the same files from Kaggle):
  <kitti-root>/training/image_2/*.png      (data_object_image_2.zip)
  <kitti-root>/training/label_2/*.txt      (data_object_label_2.zip)

KITTI has no official validation split. We use a seeded random split of the 7,481 labelled images
(default 3,712 train / 3,769 val, the sizes the YOLOv11-TWCS paper reports) and state this in the report.

Class mapping (4 classes):  Car+Van -> car, Pedestrian+Person_sitting -> pedestrian,
Cyclist -> cyclist, Truck -> truck.  Tram, Misc and DontCare are dropped.
"""
import argparse
import os
import random
import shutil

from PIL import Image

CLASS_MAP = {
    "Car": 0,
    "Van": 0,
    "Pedestrian": 1,
    "Person_sitting": 1,
    "Cyclist": 2,
    "Truck": 3,
}
NAMES = ["car", "pedestrian", "cyclist", "truck"]


def convert_label(label_path, img_w, img_h):
    lines = []
    with open(label_path) as f:
        for row in f:
            p = row.split()
            if len(p) < 8 or p[0] not in CLASS_MAP:
                continue
            x1, y1, x2, y2 = map(float, p[4:8])
            x1, x2 = max(0.0, x1), min(float(img_w), x2)
            y1, y2 = max(0.0, y1), min(float(img_h), y2)
            if x2 <= x1 or y2 <= y1:
                continue
            xc, yc = (x1 + x2) / 2 / img_w, (y1 + y2) / 2 / img_h
            w, h = (x2 - x1) / img_w, (y2 - y1) / img_h
            lines.append(f"{CLASS_MAP[p[0]]} {xc:.6f} {yc:.6f} {w:.6f} {h:.6f}")
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kitti-root", required=True)
    ap.add_argument("--out", default="datasets/kitti_yolo")
    ap.add_argument("--val-size", type=int, default=3769)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--link", action="store_true", help="symlink images instead of copying")
    args = ap.parse_args()

    img_dir = os.path.join(args.kitti_root, "training", "image_2")
    lab_dir = os.path.join(args.kitti_root, "training", "label_2")
    ids = sorted(os.path.splitext(f)[0] for f in os.listdir(img_dir) if f.endswith(".png"))
    ids = [i for i in ids if os.path.exists(os.path.join(lab_dir, i + ".txt"))]
    if not ids:
        raise SystemExit(f"no image/label pairs found under {args.kitti_root}/training")

    rng = random.Random(args.seed)
    rng.shuffle(ids)
    val_ids = set(ids[: args.val_size])

    for split in ("train", "val"):
        os.makedirs(os.path.join(args.out, "images", split), exist_ok=True)
        os.makedirs(os.path.join(args.out, "labels", split), exist_ok=True)

    counts = {"train": 0, "val": 0}
    boxes = {n: 0 for n in NAMES}
    for i in ids:
        split = "val" if i in val_ids else "train"
        src = os.path.abspath(os.path.join(img_dir, i + ".png"))
        dst = os.path.join(args.out, "images", split, i + ".png")
        if not os.path.exists(dst):
            if args.link:
                os.symlink(src, dst)
            else:
                shutil.copy2(src, dst)
        with Image.open(src) as im:
            w, h = im.size
        lines = convert_label(os.path.join(lab_dir, i + ".txt"), w, h)
        for ln in lines:
            boxes[NAMES[int(ln.split()[0])]] += 1
        with open(os.path.join(args.out, "labels", split, i + ".txt"), "w") as f:
            f.write("\n".join(lines) + ("\n" if lines else ""))
        counts[split] += 1

    print("images :", counts)
    print("boxes  :", boxes)
    print("written:", os.path.abspath(args.out))


if __name__ == "__main__":
    main()
