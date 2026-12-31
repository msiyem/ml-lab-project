# YOLOv9 COCO comparison

Headline AP, AP50, and AP75 are shown first. A difference of 0.5 AP or less is marked as a match; that tolerance is a project convention, not a claim from the paper.

| Model | Paper AP | Our AP | Delta | Paper AP50 | Our AP50 | Paper AP75 | Our AP75 | AP verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| YOLOv9-T | 38.3 | 38.2 | -0.1 | 53.1 | 53.1 | 41.3 | 41.2 | match |
| YOLOv9-S | 46.8 | 46.9 | +0.1 | 63.4 | 63.4 | 50.7 | 50.7 | match |
| YOLOv9-M | 51.4 | 51.4 | +0.0 | 68.1 | 68.1 | 56.1 | 56.1 | match |
| YOLOv9-C | 53.0 | 53.0 | +0.0 | 70.2 | 70.3 | 57.8 | 57.8 | match |
| YOLOv9-E | 55.6 | 55.6 | +0.0 | 72.8 | 72.8 | 60.6 | 60.6 | match |

## AP by object size

| Model | AP-S paper | AP-S ours | Delta | AP-M paper | AP-M ours | Delta | AP-L paper | AP-L ours | Delta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| YOLOv9-T | 18.6 | 18.6 | +0.0 | 42.3 | 42.2 | -0.1 | 54.7 | 54.8 | +0.1 |
| YOLOv9-S | 26.6 | 26.5 | -0.1 | 56.0 | 52.0 | -4.0 | 64.5 | 64.5 | +0.0 |
| YOLOv9-M | 33.6 | 33.7 | +0.1 | 57.0 | 57.0 | +0.0 | 68.0 | 67.9 | -0.1 |
| YOLOv9-C | 36.2 | 36.3 | +0.1 | 58.5 | 58.6 | +0.1 | 69.3 | 69.1 | -0.2 |
| YOLOv9-E | 40.2 | 39.6 | -0.6 | 61.0 | 61.0 | +0.0 | 71.4 | 71.4 | +0.0 |

The YOLOv9-S medium-object result is 4.0 points below the paper and should be investigated or explained in the report. YOLOv9-E small-object AP is 0.6 points below. The aggregate AP values alone do not show these differences.

Full results, including parameter count and FLOPs, are in [`comparison.csv`](comparison.csv). Settings and runtime are in [`environment.json`](environment.json); per-model evaluator output is in `../logs/`.
