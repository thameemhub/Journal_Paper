# Round 20 changes (option A), DRAFT 2026-11-16

Copy: `manuscript_r20_DRAFT\` (from `manuscript_r19_DRAFT\`). Nothing else touched.

## Stage 1: Tables 6-13 regenerated from the raw files

Script: `layout_tools\r20_build_tables.py` (every value read from the raw CSVs; generated cells in `TABLE_VALUES_DRAFT.json`).
Layout: `figures\src\table_layout_DRAFT.tex` (copy of `layout_tools\table_layout_DRAFT.tex`), loaded after `tablestyleA.tex`; macros of Tables 1-5 unchanged. Tables 1-5 unchanged. All eight tables 322-357 pt wide (text block 360 pt), 0 overfull boxes.

Structural changes (rows and columns), with reason:

| Table | Change | Reason |
|---|---|---|
| 6 | Deleted rows YOLOv9s, YOLOv10s, YOLO11s ("Limited Data") and the "Data Regime" column | no limited-data YOLO run exists; the raw YOLO runs used the full training split |
| 6 | FNR of Faster R-CNN and Meta R-CNN now an en dash | no FNR in their raw outputs |
| 6 | Pooled missed/total and Wilson 95% intervals in the note | author's rule |
| 7 | Same rows; values from raw | - |
| 8 | Deleted row YOLO11s; table transposed (rows = categories, columns = methods) so that mean ± std fits 5 in; Faster R-CNN per-class cells en dash | no limited-data YOLO run; raw Faster R-CNN has no per-class AP |
| 9 | Values from raw; "best seed" bolding removed; per-seed missed counts and Wilson interval in the note | - |
| 10 | Metrics now those defined in the raw files (mAP@0.5, mAP@0.5:0.95 over the evaluated classes) instead of nAP50/nAP/bAP50; setting "no target training, 1 run" instead of "K=10 (Target)"; added test images and evaluated classes; deleted row "External Benchmark Mean" | raw external runs are zero-shot single runs; the mean was not in any raw file and averages different class sets |
| 11 | Module descriptions moved into the note (option b); added column "Missed" (summed over 3 seeds); Wilson intervals in the note | author's option (b) and rule |
| 12 | Counts from raw; panel (c) no-cap now 15 detected, 0 escaped (was 14 and 1); defect escapes 0/28 | raw `confusion_matrices.csv` |
| 13 | Latency, p95 and FPS of the three two-stage detectors and the Meta R-CNN parameter count now en dashes; YOLO rows kept (their values match `speed.csv`) and labelled "full training split" | no latency measurement in any raw output |

Deleted table rows (YOLO, limited data): Table 6 rows YOLOv9s / YOLOv10s / YOLO11s; Table 8 row YOLO11s.
