# YOLOv9 COCO Evaluation Report

## 1. Objective

Evaluate the authors' released YOLOv9-T/S/M/C/E checkpoints on COCO val2017 and compare the results with Table 1 of the YOLOv9 paper. This is released-checkpoint evaluation; it does not reproduce the paper's 500-epoch training run.

## 2. Reproducibility details

- Official implementation commit: `5b1ea9a8b3f0ffe4fe0e203ec6232d788bb3fcff` (recorded in `results/environment.json`).
- Runtime: see Python, PyTorch, CUDA, and GPU fields in `results/environment.json`.
- Checkpoints: official converted YOLOv9-T/S/M/C/E release weights, downloaded by the notebook.
- Evaluation settings: image size 640, batch size 16, confidence threshold 0.001, NMS IoU 0.7. The notebook uses GPU 0 when CUDA is available.
- Reproduction steps: run `notebook/YOLOv9_COCO_Reproduction.ipynb` from top to bottom in Colab.

## 3. Results

Insert the headline comparison from `results/comparison.md`. Full metrics, including AP for small, medium, and large objects, are in `results/comparison.csv`. The headline AP values are within 0.1 points of the paper for all five models. YOLOv9-S medium-object AP is 4.0 points below the paper (52.0 vs. 56.0), and YOLOv9-E small-object AP is 0.6 points below (39.6 vs. 40.2); discuss these differences rather than describing every metric as a match.

## 4. Limitations

This project evaluates released weights rather than retraining from scratch. The checked-in results are one evaluation run per model on COCO val2017. They do not establish performance on a driving dataset.
