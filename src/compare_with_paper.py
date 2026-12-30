"""Put our numbers next to the paper's (what the marking scheme asks for) and flag the gap.

Reads  configs/paper_reported.csv  and  results/metrics/*.json
Writes results/comparison.csv and results/comparison.md
"""
import csv
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOL = 0.5  # AP points; differences below this are "matches"


def load_paper():
    with open(os.path.join(ROOT, "configs", "paper_reported.csv")) as f:
        return {r["model"]: r for r in csv.DictReader(f)}


def load_ours():
    ours = {}
    for p in glob.glob(os.path.join(ROOT, "results", "metrics", "*.json")):
        with open(p) as f:
            d = json.load(f)
        ours[d["model"]] = d
    return ours


def main():
    paper, ours = load_paper(), load_ours()
    rows = []
    for model, d in sorted(ours.items()):
        if model not in paper:
            continue  # skip metrics without a matching paper-reported COCO row
        p = paper[model]
        # prefer pycocotools numbers (0-1 scale) because the paper uses COCO AP
        if "coco_ap" in d:
            ap, ap50 = d["coco_ap"] * 100, d.get("coco_ap50", float("nan")) * 100
            src = "pycocotools"
        else:
            ap, ap50 = d["map50_95"] * 100, d["map50"] * 100
            src = "val.py"
        delta = ap - float(p["ap"])
        rows.append(
            {
                "model": model,
                "paper_AP": float(p["ap"]),
                "our_AP": round(ap, 1),
                "delta_AP": round(delta, 1),
                "paper_AP50": float(p["ap50"]),
                "our_AP50": round(ap50, 1),
                "metric_source": src,
                "verdict": "matches (|d|<=%.1f)" % TOL if abs(delta) <= TOL else "gap - explain",
            }
        )
    if not rows:
        raise SystemExit("no overlapping models; run scripts/03_eval_pretrained.sh first")

    out_csv = os.path.join(ROOT, "results", "comparison.csv")
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    out_md = os.path.join(ROOT, "results", "comparison.md")
    with open(out_md, "w") as f:
        f.write("| Model | Paper AP | Our AP | Delta | Paper AP50 | Our AP50 | Source | Verdict |\n")
        f.write("|---|---|---|---|---|---|---|---|\n")
        for r in rows:
            f.write(
                f"| {r['model']} | {r['paper_AP']} | {r['our_AP']} | {r['delta_AP']:+} | "
                f"{r['paper_AP50']} | {r['our_AP50']} | {r['metric_source']} | {r['verdict']} |\n"
            )
        f.write(
            "\nPossible reasons for a gap (write which one applies in the report): "
            "converted vs original weights, repo commit differs from paper release, "
            "batch size / image size / --conf / --iou settings, library versions, "
            "COCO annotation file version.\n"
        )
    print(open(out_md).read())


if __name__ == "__main__":
    main()
