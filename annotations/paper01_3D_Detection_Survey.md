# Paper #1 – A Survey of Deep Learning-Based 3D Object Detection Methods for Autonomous Driving Across Different Sensor Modalities

Valverde, Moutinho, Zacchi · Sensors 2025, 25(17), 5264 · DOI 10.3390/s25175264 · open access
https://www.mdpi.com/1424-8220/25/17/5264 (PDF also on PMC: PMC12431044)

**Why chosen:** it covers the whole 3D side of our domain (camera, LiDAR, radar, fusion) in one place, has
benchmark tables on KITTI / nuScenes / Waymo we can use in the comparative analysis, and lists challenges that
back our research-gap section. It counts as one of the (max 3) survey papers in the list, and we use it as a
reference point, **not** as our taxonomy: our taxonomy must be our own.

## Highlights + margin notes

| Where | Colour | Highlight | Margin note |
|---|---|---|---|
| Abstract / 1.2 Scope | yellow | Taxonomy by input modality, chronological evolution, quantitative comparison | Contribution = organised by **sensor**. Ours mixes task (2D/3D), method family and robustness, so we differ. |
| Sections 2–3 | blue | Problem definition, data representations, sensors; datasets and metrics (KITTI, nuScenes, Waymo) | Use for our "Datasets and evaluation" section: KITTI AP_3D easy/moderate/hard, nuScenes mAP + NDS, Waymo L1/L2 mAP. |
| 4.1 Taxonomy | green | Camera (mono, stereo, multi-view), LiDAR (projection, point, voxel, point–voxel), radar, multi-modal (early, mid, late fusion) | Where our #16 BEVFusion, #17 StreamPETR, #18 SAFDNet, #19 BiCo-Fusion, #20 LCF3D would sit. Our #20 is explicitly *late* fusion. |
| Section 5 tables | orange | nuScenes fusion: UniTR mAP 70.9 / NDS 74.5, FUTR3D 69.4 / 72.1; LiDAR: RoPETR 64.8 / 70.9; camera: BEVDepth 52 / 60.9 | Fusion > LiDAR-only > camera-only on nuScenes in these tables. Copy the exact rows into our comparison table after checking the PDF. |
| Section 5 tables | orange | KITTI car AP_3D (easy/mod/hard): VirConvNet 92.48 / 87.20 / 82.45; TED 91.61 / 85.28 / 80.68 | Different papers use different splits and test settings, so check footnotes before comparing. |
| Section 5 / 6 | yellow | 205 methods reviewed in total | Note for the list: this is a **survey**, counts toward the max of 3. |
| Challenges | red | Adverse weather and lighting hurt sensors; monocular depth is ill-posed; 3D datasets fewer and less standardised; fusion needs calibration, synchronisation and costs compute; radar data sparse, few large radar datasets | Direct evidence for our gaps: weather robustness (links to #21–#24) and the compute cost of fusion vs edge deployment. |
| Future directions | green | Robustness to sensor degradation, scalable fusion, cross-domain generalisation, foundation models and self-supervision, distillation, NeRF-style representations, lower latency/energy | Compare with what newer 2026 papers in our list actually do. Which stated directions are *still* untested in our papers? That is a possible own gap. |

## Position in our taxonomy
Survey (3D). Use it as the reference for the 3D branches; the 2D-detector and weather papers are outside its scope,
so the survey says nothing about YOLO variants.

## Questions you could be asked
1. What are the main sensor modalities and the trade-offs between them?
2. Early vs mid-level vs late fusion: what is the difference, and which of our papers is which?
3. Why are numbers from different 3D papers not always directly comparable?
4. What does the survey say about adverse weather, and how do our weather papers respond?
