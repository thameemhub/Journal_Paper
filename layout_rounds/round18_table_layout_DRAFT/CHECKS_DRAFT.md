# Layout test checks (DRAFT 2026-11-16)

Built by `layout_tools/check_table_layout.py`. Column boundaries come from each table's own column spec (widths + 6 pt gaps, flush with the rules). Character tolerance 0.3 bp; decimal-point tolerance 0.25 bp (see DEC_TOL in the script).

## pdfLaTeX (13 pages)

| Page | Table | Rule length (bp; 360 pt = 358.65 bp) | Chars outside their column | +- split | Hyphen at line end | Decimal columns: max spread (bp) | Result |
|---|---|---|---|---|---|---|---|
| 1 | OLD tab:head_layer_config | 342.98 | (old layout, not checked) | | | | |
| 2 | NEW tab:head_layer_config | 358.65 | 0 | 0 | 0 | no decimals | PASS |
| 3 | OLD tab:dataset_counts | 345.02 | (old layout, not checked) | | | | |
| 4 | NEW tab:dataset_counts | 358.65 | 0 | 0 | 0 | no decimals | PASS |
| 5 | OLD tab:box_scale_stats | 291.71 | (old layout, not checked) | | | | |
| 6 | NEW tab:box_scale_stats | 358.65 | 0 | 0 | 0 | 0.016 over 4 groups | PASS |
| 7 | OLD tab:related_datasets | 345.58 | (old layout, not checked) | | | | |
| 8 | NEW tab:related_datasets | 358.65 | 0 | 0 | 0 | no decimals | PASS |
| 9 | OLD tab:cross_dataset_specs | 340.48 | (old layout, not checked) | | | | |
| 10 | NEW tab:cross_dataset_specs | 358.65 | 0 | 0 | 0 | no decimals | PASS |
| 11 | NEW P-A, std 8 pt | 376.09 | 0 | 0 | 0 | 0.206 over 9 groups | WIDTH > 360 pt |
| 12 | NEW P-B, std 7 pt | 368.12 | 0 | 0 | 0 | 0.142 over 9 groups | WIDTH > 360 pt |
| 13 | NEW P-C, std 7 pt, short header | 358.65 | 0 | 0 | 0 | 0.138 over 9 groups | PASS |

## Tectonic (13 pages)

| Page | Table | Rule length (bp; 360 pt = 358.65 bp) | Chars outside their column | +- split | Hyphen at line end | Decimal columns: max spread (bp) | Result |
|---|---|---|---|---|---|---|---|
| 1 | OLD tab:head_layer_config | 342.94 | (old layout, not checked) | | | | |
| 2 | NEW tab:head_layer_config | 358.66 | 0 | 0 | 0 | no decimals | PASS |
| 3 | OLD tab:dataset_counts | 345.03 | (old layout, not checked) | | | | |
| 4 | NEW tab:dataset_counts | 358.66 | 0 | 0 | 0 | no decimals | PASS |
| 5 | OLD tab:box_scale_stats | 291.48 | (old layout, not checked) | | | | |
| 6 | NEW tab:box_scale_stats | 358.66 | 0 | 0 | 0 | 0.007 over 4 groups | PASS |
| 7 | OLD tab:related_datasets | 345.54 | (old layout, not checked) | | | | |
| 8 | NEW tab:related_datasets | 358.66 | 0 | 0 | 0 | no decimals | PASS |
| 9 | OLD tab:cross_dataset_specs | 340.47 | (old layout, not checked) | | | | |
| 10 | NEW tab:cross_dataset_specs | 358.66 | 0 | 0 | 0 | no decimals | PASS |
| 11 | NEW P-A, std 8 pt | 376.09 | 0 | 0 | 0 | 0.000 over 9 groups | WIDTH > 360 pt |
| 12 | NEW P-B, std 7 pt | 368.12 | 0 | 0 | 0 | 0.000 over 9 groups | WIDTH > 360 pt |
| 13 | NEW P-C, std 7 pt, short header | 358.66 | 0 | 0 | 0 | 0.000 over 9 groups | PASS |

PNGs (150 dpi, pdfLaTeX): `png/`; `compare_*.png` = old layout (left) | new macros (right).
