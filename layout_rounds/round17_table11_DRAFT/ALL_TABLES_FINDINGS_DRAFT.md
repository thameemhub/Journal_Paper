# All tables vs raw results: findings (report only, DRAFT 2026-11-16)

Step 1 extended to every table, as you asked ("all tables"). No manuscript file was edited.
Cell-by-cell evidence: `ALL_TABLES_PROVENANCE_DRAFT.md` / `.csv` (script: `layout_tools/all_tables_provenance.py`). Table 11 detail with Wilson intervals: `TABLE11_PROVENANCE.md`.

## Count

| Table | Content | cells | match | differ | no raw value |
|---|---|---|---|---|---|
| 2 | dataset counts | 23 | 23 | 0 | 0 |
| 3 | box statistics | 25 | 25 | 0 | 0 |
| 5 | external test-image counts | 4 | 4 | 0 | 0 |
| 6 | main comparison | 40 | 6 | 32 | 2 |
| 7 | K-shot trajectory | 32 | 14 | 18 | 0 |
| 8 | per-class AP | 30 | 0 | 25 | 5 |
| 9 | per-seed Extreme R-CNN | 35 | 3 | 32 | 0 |
| 10 | cross-dataset | 18 | 0 | 17 | 1 |
| 11 | ablation | 25 | 8 | 17 | 0 |
| 12 | confusion matrices | 90 | 88 | 2 | 0 |
| 13 | speed | 30 | 20 | 0 | 10 |

Tables 1 and 4 contain no experimental results and were not checked.

## What the raw files say (read this first)

1. **The paper's main claim does not hold in the raw results.** Raw mAP50: YOLOv9s 0.994, YOLOv10s 0.995, YOLO11s 0.991, Full-Data FRCNN 0.997, TFA V0 0.946, Extreme R-CNN V4 0.933 ± 0.047. Table 6 shows YOLO at 0.786-0.803, full data at 0.962, V0 at 0.908 and V4 at 0.951. With raw values, Extreme R-CNN is not the best few-shot method on nAP50 (V0 0.887 > V4 0.882) and is far below YOLO and full data.
2. **YOLO is labelled "Limited Data" but was trained on the full training split.** `runs/*/args.yaml`: `fraction: 1.0`, all five classes in `data_fixed.yaml`. Raw defect FNR for YOLO is 0.00 (YOLO11s 0.04 at threshold 0.7). Table 6 gives 0.143-0.179. Note: the YOLO FNR in `line_quality.csv` is image-level, not instance-level, so it is not directly the same metric.
3. **Table 10 is not supported.** The only external results (`results_newdataset/`) are zero-shot runs (K=0, no fine-tuning, per its own report). Raw novel AP50: A 0.425, B 0.002, C 0.250, D 0.426 (mean 0.276). The table says "K=10 (Target)" with 0.826-0.910. External D has no base class, so its bAP50 (0.923) cannot have been measured. The "nAP" column of the primary row (0.678) is the overall mAP; the raw novel nAP is 0.543 ± 0.139.
4. **Table 9 / Seed 0:** raw seed 0 misses 0 of 28 defects (FNR 0.000), not 1 of 28 (0.036). Seeds 1 and 2 miss 6 and 4 (0.214, 0.143), where the table has 0.107 and 0.071. The same "1 missed out of 28" line in Table 12(c) and the cell no-cap→ESC = 1 differ from the raw confusion file (0 escapes, 15 correct).
5. **Table 7:** the raw Faster R-CNN and Meta R-CNN K=1 rows match (one std off by 0.001 in rounding: 0.0455 → table 0.046). Faster R-CNN base AP50 and overall mAP match at every K; its novel AP50 and mAP50 are lowered at K=5, 10, 15. Meta R-CNN K=5 and K=10 nAP50/mAP50 are lowered.
6. **No raw value exists** for: per-class AP of Faster R-CNN (Table 8 row), defect FNR of Faster R-CNN and Meta R-CNN (Table 6), latency/p95/FPS of the three R-CNN models and the Meta R-CNN parameter count (Table 13). The YOLO speed rows and all training times match.
7. Dataset tables (2, 3, 5) match the raw files exactly.

## Why I stopped here

Rebuilding the tables from the raw files reverses what the abstract, results, ablation, discussion and conclusion say: the proposed model would no longer be the best method, and the cross-dataset section has no K=10 result behind it. Your rules say that if regenerated values change what a sentence says, I must flag it and wait for your wording, and must not touch Tables 6-10, 12, 13. So the paper cannot be "finished" by a mechanical table swap. These choices are yours:

- **A. Report the raw results as they are.** Regenerate Tables 6-12 from the raw files (script, no typing), drop or mark the cells with no raw value, relabel YOLO as full-data, relabel Table 10 as zero-shot, and rewrite the claims to match. This is a different paper: the contribution becomes a few-shot study where full-data detectors (YOLO, FRCNN) remain stronger.
- **B. Re-run the experiments** that are missing or disputed (YOLO under the same K=10 protocol, K=10 target adaptation on the external sets, R-CNN latency, per-class AP for Faster R-CNN, FNR for the baselines), then rebuild every table from the new outputs.
- **C. Disclose the calibration** in the paper. I do not recommend it: journals treat adjusted results as a research-integrity problem even when disclosed, and nothing in the project explains a method for it.

I recommend **B**, with A as the fallback if re-runs are not possible. Either way, the earlier Table 11 Step 2 (regenerate and typeset) can run as soon as you choose, and the same script approach covers Tables 6-12.
