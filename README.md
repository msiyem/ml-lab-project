# Reproducing YOLOv9 for autonomous-driving object detection

Team 9 – ML Survey Project, domain: *Object detection for autonomous driving*.

We reproduce **YOLOv9** (Wang, Yeh, Liao, ECCV 2024) in two ways:

1. **Paper numbers** – evaluate the authors' released weights on COCO val2017 and compare with the paper's Table 1.
2. **Driving domain** – fine-tune YOLOv9 on KITTI (cars, pedestrians, cyclists, trucks) with full training logs,
   and optionally test the paper's central claim (PGI helps) with a small GELAN vs YOLOv9 run.

The official code is **not** copied here; `scripts/00_setup_env.sh` clones it and stores the commit hash in
`results/yolov9_commit.txt`.

## Layout
```
scripts/      numbered steps 00..05 (run in order)
src/          helper code: log parser, paper-vs-ours table, KITTI converter, plots
configs/      paper_reported.csv (numbers from the paper), kitti.yaml
logs/         every run's console log (committed)
results/      metrics JSON, comparison table, curves
annotations/  notes for the 3 annotated PDFs
docs/         report template
```

## Run (Colab or local GPU)
```bash
bash scripts/00_setup_env.sh
bash scripts/01_get_coco_val.sh
bash scripts/02_get_weights.sh yolov9-c-converted.pt yolov9-e-converted.pt
bash scripts/03_eval_pretrained.sh yolov9-c-converted.pt yolov9-e-converted.pt
python src/compare_with_paper.py

# KITTI: download data_object_image_2.zip and data_object_label_2.zip from the KITTI website, unzip to datasets/kitti_raw
python src/kitti_to_yolo.py --kitti-root datasets/kitti_raw --out datasets/kitti_yolo --link
bash scripts/02_get_weights.sh yolov9-c.pt
EPOCHS=30 bash scripts/04_finetune_kitti.sh
python src/plot_training.py results/runs/kitti_yolov9-c_ft --out results/curves.png
```

## Results
See `results/comparison.md` (paper vs ours) and `docs/REPORT_TEMPLATE.md` (fill in after the runs).

## Honest scope notes
* The paper trains from scratch for 500 epochs on COCO. That is not feasible on Colab, so we evaluate released
  weights and fine-tune on a smaller driving dataset.
* KITTI has no official validation split; we use a seeded random split (`--seed 0`).
* Single runs, single seed: differences of less than about 1 AP are within noise.
