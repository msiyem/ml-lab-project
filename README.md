# YOLOv9 COCO Result Reproduction

**Team 9 · Machine Learning Survey Project**

This repository evaluates the authors' released YOLOv9 weights on COCO val2017 and compares the result with the YOLOv9 paper. The scope is a released-weight evaluation; it does not retrain the model from scratch.

## Recorded result

The checked-in YOLOv9-C evaluation reports COCO AP **53.0** and AP50 **70.3**, compared with the paper's reported 53.0 and 70.2. See [`results/comparison.md`](results/comparison.md), [`results/metrics/yolov9-c.json`](results/metrics/yolov9-c.json), and the evaluation log in `logs/`.

## Reproduce the evaluation

Run from the repository root in a Bash environment with a supported Python and PyTorch installation. The scripts download the official code, COCO validation data, and model weights into ignored local directories.

```bash
bash scripts/00_setup_env.sh
bash scripts/01_get_coco_val.sh
bash scripts/02_get_weights.sh yolov9-c-converted.pt
bash scripts/03_eval_pretrained.sh yolov9-c-converted.pt
python src/compare_with_paper.py
```

Evaluation defaults are image size 640, batch size 32, and device 0. Override them with `IMG`, `BATCH`, and `DEVICE` as needed.

## Scope and limitations

- The paper trains from scratch on COCO for 500 epochs. This project evaluates released weights and does not reproduce that full training run.
- The checked-in comparison covers YOLOv9-C and one evaluation run. Small differences should not be treated as statistically meaningful.
- COCO evaluation measures general object detection performance. This repository does not run a driving-dataset fine-tuning experiment or claim a driving-domain result.

## Repository layout

```text
annotations/  Paper reading notes and references
configs/      Paper-reported COCO metrics
docs/         COCO reproduction report template
logs/         Committed setup and evaluation logs
results/      COCO metrics and paper comparison
scripts/      Environment, data, weights, and evaluation steps
src/          Environment checks and result-processing utilities
```

## References

- Wang, C.-Y., Yeh, I.-H., and Liao, H.-Y. M. “YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information.” ECCV 2024. [Paper](https://arxiv.org/abs/2402.13616) · [Official implementation](https://github.com/WongKinYiu/yolov9)
- Lin, T.-Y., et al. “Microsoft COCO: Common Objects in Context.” [COCO dataset](https://cocodataset.org/)
