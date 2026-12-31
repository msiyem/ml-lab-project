# YOLOv9 COCO evaluation reproduction

This repository evaluates the authors' released YOLOv9 checkpoints on COCO val2017. It does not retrain the models from scratch.

## Run it

Open [`notebook/YOLOv9_COCO_Reproduction.ipynb`](notebook/YOLOv9_COCO_Reproduction.ipynb) in Google Colab and run the cells from top to bottom. The notebook pins the official YOLOv9 repository commit, downloads COCO val2017 and the selected released weights, evaluates the requested models, and writes metrics, logs, and a paper comparison.

At the top of the notebook, set `MODELS` to choose checkpoints. The default evaluates YOLOv9-T/S/M/C/E. `BATCH` defaults to 16 for a 16 GB Colab T4; reduce it if you run out of GPU memory. The first run downloads several gigabytes and may take a while. Colab runtime files are temporary, so download the results ZIP produced by the last cell.

## Recorded results

The checked-in runs use image size 640, batch size 16, confidence threshold 0.001, and NMS IoU 0.7 on a Tesla T4. Headline COCO AP is close to the paper for all five models:

| Model | Paper AP | Reproduced AP | Delta | Paper AP50 | Reproduced AP50 |
|---|---:|---:|---:|---:|---:|
| YOLOv9-T | 38.3 | 38.2 | -0.1 | 53.1 | 53.1 |
| YOLOv9-S | 46.8 | 46.9 | +0.1 | 63.4 | 63.4 |
| YOLOv9-M | 51.4 | 51.4 | 0.0 | 68.1 | 68.1 |
| YOLOv9-C | 53.0 | 53.0 | 0.0 | 70.2 | 70.3 |
| YOLOv9-E | 55.6 | 55.6 | 0.0 | 72.8 | 72.8 |

Headline AP closely matches, but not every size-specific metric does. YOLOv9-S medium-object AP is 52.0 versus 56.0 in the paper (4.0 points lower); YOLOv9-E small-object AP is 39.6 versus 40.2 (0.6 lower). See [`results/comparison.csv`](results/comparison.csv) for every recorded metric and [`results/comparison.md`](results/comparison.md) for the headline table. These differences should be discussed in any report rather than hidden by the headline AP match.

The run environment and settings are in [`results/environment.json`](results/environment.json); per-model console logs and parsed metrics are in `logs/` and `results/metrics/`.

## References and scope

- Wang, C.-Y., Yeh, I.-H., and Liao, H.-Y. M. “YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information.” [Paper](https://arxiv.org/abs/2402.13616) · [Official code](https://github.com/WongKinYiu/yolov9)
- [COCO dataset](https://cocodataset.org/)

The project evaluates released weights; it does not reproduce the paper's 500-epoch training run. COCO results do not establish performance on a driving dataset. Source paper PDFs are kept local and are not required to run the notebook.
