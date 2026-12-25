# Paper #4 – YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information

Wang, Yeh, Liao · ECCV 2024 (LNCS 15089) · https://link.springer.com/chapter/10.1007/978-3-031-72751-1_1
Annotated from the arXiv text (2402.13616); section numbers may differ slightly in the ECCV PDF.

**Why chosen:** it anchors the YOLO family branch, official code and weights are public,
and the headline numbers are on MS COCO val, which is cheap to re-run. This is the paper we reproduce.

## Highlights + margin notes

| Where | Colour | Highlight | Margin note (transfer into the PDF) |
|---|---|---|---|
| Abstract / Intro | yellow | The argument that layer-by-layer feature extraction loses information and gives unreliable gradients | Core problem = **information bottleneck**. Not a new block, a new *training* idea. |
| Method – PGI | green | PGI = auxiliary reversible branch that supplies reliable gradients to the main branch; multi-level auxiliary information | Aux branch exists **only in training**; inference uses the main branch, so **no extra inference cost**. Ask: what makes the branch "reversible" and why is that better than plain deep supervision? |
| Method – GELAN | green | GELAN generalises ELAN (CSPNet + ELAN gradient-path design) so any computational block can be used | Flexible block choice; CSP blocks won the ablation, so YOLOv9 uses CSP-ELAN. |
| Ablation – blocks | orange | GELAN-S AP: Conv 44.8, Res 44.3, Dark 44.5, CSP 45.5 | CSP best by ~0.7 AP over Conv. Small differences, single run each. |
| Ablation – PGI | orange | GELAN → +PGI AP: S 46.7→46.8, M 51.1→51.4, C 52.5→53.0, E 55.0→55.6 | Gain is +0.1 / +0.3 / +0.5 / +0.6: **grows with model size**. Our KITTI ablation (v0.7) tests this on a small model, so expect noise. |
| Ablation – deep supervision | orange | Deep supervision gave about −0.2 to +0.3 AP, no consistent gain; PGI helped at every size | Supports the claim that PGI is more than ordinary auxiliary supervision. |
| Table 1 (COCO val) | orange | S 46.8 AP (7.1M params, 26.4 GFLOPs); M 51.4 (20.0M, 76.3G); C 53.0 (25.3M, 102.1G); E 55.6 (57.3M, 189.0G). AP50: 63.4 / 68.1 / 70.2 / 72.8 | **These are our reproduction targets** (`configs/paper_reported.csv`). Re-check each number in your PDF. The text I read showed APs/APm values for YOLOv9-S that looked odd (APm far above APs), so verify that row visually. |
| Training settings | blue | Train from scratch on COCO 2017, 500 epochs, SGD (momentum 0.937, wd 0.0005), lr 0.01→0.0001, 3 warm-up epochs, mosaic off for last 15 epochs | We **cannot** retrain 500 epochs on Colab, so v0.3 evaluates the released weights and v0.5 fine-tunes on KITTI. Say this openly in the report. |
| Whole paper | red | Evaluation only on MS COCO, detection only | **Gap for our domain:** no driving dataset, no adverse weather, no small-object/occlusion study, no edge-latency measurement on automotive hardware. |

## Position in our taxonomy
Branch "2D YOLO family". Baseline to compare YOLO-variant driving papers against (#6, #7, #10, #23 modify other YOLO versions: v8, v5, v8n, v11).

## Questions you could be asked
1. What problem does PGI solve and why is there no inference cost?
2. How does GELAN differ from ELAN and CSPNet?
3. Why does your reproduced AP differ (or not) from 53.0 for YOLOv9-C?
4. Why did you not train 500 epochs from scratch?
5. Which limitation matters most for autonomous driving?
