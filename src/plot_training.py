"""Plot training curves from YOLOv9 run folders (results.csv) so the report has figures.

Usage: python src/plot_training.py results/runs/kitti_yolov9-c_ft [more run dirs...] --out results/curves.png
"""
import argparse
import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def read_run(run_dir):
    path = os.path.join(run_dir, "results.csv")
    with open(path) as f:
        rows = list(csv.reader(f))
    header = [h.strip() for h in rows[0]]
    cols = {h: [] for h in header}
    for r in rows[1:]:
        if len(r) != len(header):
            continue
        for h, v in zip(header, r):
            try:
                cols[h].append(float(v))
            except ValueError:
                cols[h].append(float("nan"))
    return cols


def find(cols, *needles):
    for h in cols:
        if all(n.lower() in h.lower() for n in needles):
            return h
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--out", default="results/curves.png")
    args = ap.parse_args()

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    panels = [
        ("train box loss", ("train", "box_loss")),
        ("val mAP@0.5", ("metrics", "map_0.5")),
        ("val mAP@0.5:0.95", ("metrics", "map_0.5:0.95")),
    ]
    for run in args.runs:
        cols = read_run(run)
        label = os.path.basename(os.path.normpath(run))
        for ax, (title, needles) in zip(axes, panels):
            h = find(cols, *needles)
            if h is None:
                continue
            ax.plot(range(1, len(cols[h]) + 1), cols[h], label=label)
            ax.set_title(title)
            ax.set_xlabel("epoch")
    for ax in axes:
        ax.grid(alpha=0.3)
    axes[0].legend(fontsize=8)
    fig.tight_layout()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    fig.savefig(args.out, dpi=150)
    print("saved", args.out)


if __name__ == "__main__":
    main()
