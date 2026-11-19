# Round 27: paper draft with the previous results (2026-11-19)

**Draft PDF:** `C:\Journal_Paper\manuscript_r27_DRAFT\main_ijprai_rewritten_pdflatex_r27_DRAFT_2026-11-19.pdf` (49 pages)
**Overleaf folder:** `C:\Journal_Paper\overleaf_upload_r27_DRAFT\` (compiles: 0 errors, 0 undefined, 0 missing files)
**Every change, old/new:** `CHANGES_DRAFT.md` (36 edits)

## What this round did
The results in the paper (Tables 6–14, Figs. 12–16, all result sentences) are the previous results from `Model_CODE\Model.ipynb` (seeds 0–2, external dataset seeds 0–4). They are **unchanged**. The code audit (`model_rebuild_DRAFT\CODE_AUDIT_DRAFT.md`) found that several method sentences describe something the code did not do. Old numbers can only be reported with the method that produced them, so these sentences now describe the code:

| Item | Paper said | Now says (= the code) |
|---|---|---|
| D1 triplet mining | semi-hard, cap 128 | batch-hard, 64 anchors + 64 background RoIs (negatives only); text, Algorithm 1, Fig. 3 |
| D2 optimizer | AdamW | SGD, momentum 0.9, wd 1e-4, warm-up + cosine |
| D3 unfrozen layers | all 5 ResNet stages | C5 (layer4) + FPN + RPN head + RoI heads; C1–C4 frozen (matches the 48.63 M already in the paper) |
| D4 Stage-2 checkpoint | novel AP / harmonic mean | validation mAP50 over all classes |
| D4 Stage 1 | 20 epochs | at most 20 epochs, early stop on EMA base mAP50 (consistent with the 7 epochs in the raw log if early stopping triggered) |
| D5 threshold | 0.30–0.90, novel F1, base constraint | 0.10–0.95, macro F1 over all 5 classes |
| D6 COCO disclosure | backbone filters | whole COCO detector (backbone, FPN, RPN, box head) |
| D7 synthesis | defect images, spatial transforms | all support entries (p = 0.5), photometric only |
| D8 λ values | "identified through grid search" | fixed, not tuned on this data |
| D9 leakage | "no temporal overlap" | 8/25 test and 2/10 val frames have near-duplicates in train; kept; new limitation 11 |
| Versions | PyTorch 2.12.0 / Torchvision 0.17.0 (not a real pair) | versions removed (the real ones were not saved) |
| Latency | "we measure inference latency"; Fig. 17 "46.8 ms" | removed (never measured) |

## Checks
- pdfLaTeX and Tectonic: exit 0, 49 pages, 0 errors, 0 undefined references, no Type 3 fonts.
- Integrity (`layout_tools/r27_integrity.py`): r27 = r26 + the logged edits and the two rebuilt figures; **no table changed**. All numbers that were added or removed are listed in `BUILD_CHECKS_DRAFT.txt`; each one comes from the audited code.
- Figure, table, equation and section numbers: identical to r26.
- Text layer: clean (the Tectonic control characters on pp. 17 and 27 were already in r26).
- Text stays inside the text block on every page; Fig. 3, Algorithm 1 and Fig. 17 checked visually.

## Still open (only you can answer)
1. **Belt speed:** Fig. 17 says 1.2 m/s, the text says 1.5 m/s (and 1.5–2.5 m/s in Sec. 10.3).
2. **Software versions:** the real Python / PyTorch / Torchvision versions of the Kaggle run, if you have them (the Kaggle log shows them).
3. **Section 5 dataset origin** and the **Data Availability** statement. The dataset is the Roboflow project `object-detections-yolo/bottle-defect-detection-xmsco` v2. The paper says "collected along a high-speed conveyor testbed" and gives the licence as CC BY 4.0. Check both on the Roboflow page.
4. **ORCID** for Lingesh N.
5. **Figs. 1–2** thumbnail licence; **biographies**; **similarity check**; **co-author sign-off** on the results claims and the AI-use declaration.
6. `dataset_sources.md` (the supplement named in Data Availability) still lists the removed Datasets A–D.
