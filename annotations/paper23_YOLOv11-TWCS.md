# Paper #23 – YOLOv11-TWCS: Enhancing Object Detection for Autonomous Vehicles in Adverse Weather Conditions Using YOLOv11 with TransWeather Attention

Michael, Wang · Vehicles 2026, 8(1), 16 · published 12 Jan 2026 · DOI 10.3390/vehicles8010016 · open access
https://www.mdpi.com/2624-8921/8/1/16

**Why chosen:** one of the newest papers in our list (2026), shows how 2D detectors are being adapted to bad weather,
and it contains several details a careful reader can question, which is good material for the Q&A and for our own
research-gap section.

## Highlights + margin notes

| Where | Colour | Highlight | Margin note |
|---|---|---|---|
| Abstract | yellow | Adds TransWeather, CBAM and SCDown to YOLOv11; reports mAP@0.5 of 59.1% (DAWN), 81.9% (KITTI), 88.5% (Udacity); about 19–21% fewer parameters and GFLOPs; 105 FPS | Claim = **better accuracy and lighter model at once**. Check that both halves hold in the tables. |
| Method | green | TransWeather block replaces self-attention + FFN inside the PSA block of C2PSA in the last backbone stage (Dynamic-Range Self-Attention, Dual-Scale Gated FFN) | Changes only the last stage. Ask: why only there? |
| Method | green | CBAM after each C3k2 layer in the neck; SCDown replaces selected backbone downsampling convs; base model is YOLOv11m | Three separate changes. Ablation shows each alone is small. |
| Datasets | blue | DAWN: 1,020 images, 6 classes, rain/snow/fog/sandstorm. Udacity: 29,800 images, 11 classes, 26,579/3,221 split. KITTI: 7,481 labelled images, 3,712/3,769 split, 640×640, 4 classes | **DAWN is tiny (1,020 images).** The paper's headline weather result rests on it, and I did not find a stated train/val split for DAWN in the text I read. Verify. |
| Results (DAWN) | orange | TWCS: mAP@0.5 59.1, mAP@0.5:0.95 36.1, 19.32M params, 67.5 GFLOPs, 105 FPS. YOLOv11m baseline: 57.9, 35.7, 23.83M, 85.5 GFLOPs, 93 FPS. Faster R-CNN: 26.4 mAP@0.5 | Gain over baseline = **+1.2 mAP@0.5, +0.4 mAP@0.5:0.95**. No variance across seeds is reported, so is it significant? |
| Per-weather | orange | mAP@0.5 on DAWN: rain 54.0, fog 64.2, snow 73.1, sand 53.1 | Rain and sand weakest. Good evidence of which weather is still hard. |
| Ablation | orange | TransWeather alone 58.5 / 35.9; CBAM alone 58.2 / 36.0; SCDown alone 58.0 / 35.8 (all vs baseline 57.9 / 35.7) | Single modules add 0.1–0.6 mAP@0.5. Tiny effects, again single runs. |
| Generalisation | orange | KITTI 81.9 mAP@0.5 (baseline YOLOv11 80.0; TPH-YOLOv5 79.5), 245 FPS. Udacity 88.5 (baseline 84.7; TPH-YOLOv5 86.5), 146 FPS | FPS differs a lot between datasets (105 vs 245 vs 146). Ask what changed (image size? batch? hardware?). |
| KITTI section | red | Section 4.1 says 7,481 labelled KITTI images; Section 4.5 says "over 15,000 annotated images" | **Inconsistency in the paper.** Mention it as a data-reporting concern. Check the PDF to confirm before saying so in the presentation. |
| Code availability | red | Data availability statement lists the datasets as public | I did not find a code link in the text I read, so this paper is **not** a good reproduction candidate. Check the end of the paper to confirm. |
| Conclusion | yellow | Future work: denser/cluttered scenes and more extreme weather | Matches survey gaps: weather robustness is still open. |

Hardware reported: single RTX 2080 Ti (10 GB), PyTorch 2.5.1, 200 epochs on KITTI.

## Position in our taxonomy
"Weather and robustness" × "2D YOLO family". Compare with #21 (benchmark of detectors in synthetic weather),
#22 (restore then detect), #24 (diffusion augmentation) and #14 WFG-RT-DETR (transformer detector for weather):
four different strategies (architecture change, restoration, augmentation, benchmarking).

## Questions you could be asked
1. What do TransWeather, CBAM and SCDown each do?
2. How big is the improvement over YOLOv11m and is it convincing?
3. Why are DAWN results less reliable than KITTI results as evidence?
4. Name two weaknesses in how the paper reports its experiments.
5. How is the paper's strategy different from restoration (#22) or augmentation (#24)?
