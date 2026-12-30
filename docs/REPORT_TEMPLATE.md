# YOLOv9 COCO Evaluation Report

## 1. Objective

This project evaluates released YOLOv9 weights on COCO val2017 and compares the result with the paper's reported metrics.

## 2. Reproducibility details

- Official repository commit: copy from `results/yolov9_commit.txt`.
- Environment and hardware: summarize `logs/00_env_check.log`.
- Model weights: state the exact checkpoint used.
- Evaluation settings: image size, batch size, confidence threshold, IoU threshold, and device.

## 3. Results

Include the relevant row from `results/comparison.md`. Explain any difference using the evaluation log and settings.

## 4. Limitations

This project evaluates released weights; it does not reproduce the paper's 500-epoch training from scratch. The reported evaluation covers one model and one run. COCO results do not establish performance on a driving dataset.
