# Reproduction report – YOLOv9 (fill in after running)

## 1. What we reproduced
* Paper: YOLOv9, ECCV 2024. Code: official repo, commit `<from results/yolov9_commit.txt>`.
* Hardware / environment: `<from logs/00_env_check.log>`.

## 2. Experiment A – paper numbers on COCO val2017
Paste `results/comparison.md`.
* Settings: image size 640, batch `<>`, conf 0.001, IoU 0.7, weights `<converted or original>`.
* Explanation of any gap: `<your reasoning, backed by logs>`.

## 3. Experiment B – KITTI fine-tuning
* Data: 7,481 labelled images, seeded split `<train>/<val>`, 4 classes (Van merged into car, Person_sitting into pedestrian).
* Settings: model `<>`, epochs `<>`, batch `<>`, hyper-parameters `<>`.
* Result: mAP@0.5 `<>`, mAP@0.5:0.95 `<>`; curves in `results/curves.png`.
* Not comparable with the paper (different dataset); the KITTI numbers of other papers in our list use their own splits.

## 4. Experiment C (optional) – PGI vs GELAN on KITTI
* Same settings, one seed. Result `<>`. Conclusion: `<consistent with the paper's +0.5 AP for C-size, or within noise?>`.

## 5. Limitations
* No 500-epoch COCO training; single seed; random KITTI split.
