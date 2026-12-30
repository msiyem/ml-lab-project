# YOLOv9 Reproduction for Autonomous Driving

**Team 9 · Machine Learning Survey Project**
**Topic:** Object detection for autonomous driving

This repository evaluates released YOLOv9 weights on COCO val2017 and provides scripts for a KITTI fine-tuning experiment. It also includes an optional GELAN versus YOLOv9 comparison to explore the contribution of Programmable Gradient Information (PGI).

## Project scope

- **COCO evaluation:** compare released YOLOv9 checkpoints with the paper's reported results.
- **KITTI experiment:** convert KITTI labels to YOLO format and fine-tune a YOLOv9 model. This experiment is separate from the COCO comparison.
- **Optional PGI ablation:** compare GELAN-C and YOLOv9-C under the same KITTI settings. A single run is exploratory and does not establish statistical significance.

The official YOLOv9 repository is cloned by the setup script and is not included here. Its checked-out commit is recorded in `results/yolov9_commit.txt`.

## Current results

The repository contains an evaluation of YOLOv9-C on COCO val2017. The recorded COCO AP is **53.0** and AP50 is **70.3**, compared with the paper's reported 53.0 and 70.2. See [`results/comparison.md`](results/comparison.md) and [`results/metrics/yolov9-c.json`](results/metrics/yolov9-c.json) for the recorded metrics.

KITTI fine-tuning and the optional PGI ablation do not have completed result files in this repository yet. The report in `docs/REPORT_TEMPLATE.md` is a template and should be completed only after those experiments are run.

## Repository layout

```text
annotations/  Reading notes and paper references
configs/      Dataset configuration and paper-reported metrics
docs/         Report template
logs/         Committed setup and evaluation logs
results/      COCO metrics and paper comparison
scripts/      Reproducible setup, download, evaluation, and training commands
src/          Dataset conversion and result-processing utilities
```

## Reproduce the COCO evaluation

Run from the repository root in a Bash environment with a supported Python and PyTorch installation. The scripts download the official code, data, and model weights into ignored local directories.

```bash
bash scripts/00_setup_env.sh
bash scripts/01_get_coco_val.sh
bash scripts/02_get_weights.sh yolov9-c-converted.pt
bash scripts/03_eval_pretrained.sh yolov9-c-converted.pt
python src/compare_with_paper.py
```

Evaluation defaults are image size 640, batch size 32, and device 0. Override them with `IMG`, `BATCH`, and `DEVICE`, for example:

```bash
BATCH=16 DEVICE=0 bash scripts/03_eval_pretrained.sh yolov9-c-converted.pt
```

## Run the KITTI experiment

Download the KITTI object detection images and labels from the official KITTI benchmark, then extract them under `datasets/kitti_raw`.

```bash
python src/kitti_to_yolo.py --kitti-root datasets/kitti_raw --out datasets/kitti_yolo --link
bash scripts/02_get_weights.sh yolov9-c.pt
EPOCHS=30 bash scripts/04_finetune_kitti.sh
```

The converter uses a seeded random train/validation split. KITTI results are not directly comparable to COCO AP or to results from papers using different splits and evaluation settings.

## Limitations

- The original paper trains from scratch on COCO for 500 epochs. This project evaluates released weights instead of reproducing that full training run.
- The KITTI experiment uses a project-defined random split rather than an official validation split.
- The reported COCO evaluation is one model and one run. Small metric differences should not be treated as statistically meaningful.
- The optional PGI comparison is a small, single-seed experiment.

## References

- Wang, C.-Y., Yeh, I.-H., and Liao, H.-Y. M. “YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information.” ECCV 2024. [Paper](https://arxiv.org/abs/2402.13616) · [Official implementation](https://github.com/WongKinYiu/yolov9)
- KITTI Vision Benchmark Suite. [Object detection benchmark](https://www.cvlibs.net/datasets/kitti/eval_object.php?obj_benchmark=2d)
