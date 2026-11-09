# Layout & Typography Changelog

*Journal*: *International Journal of Pattern Recognition and Artificial Intelligence* (IJPRAI, World Scientific)  
*Document Class*: `ws-ijprai` (v1.5g)  
*File Under Revision*: `manuscript/main_ijprai.tex` and modular section files  

---

## Step 0: Baseline Diagnosis (2026-11-05)

- **Completed**: Baseline diagnostic compilation with `--keep-logs`.
- **Created**: [`LAYOUT_AUDIT.md`](file:///c:/Journal_Paper/LAYOUT_AUDIT.md) detailing:
  - 0 fatal errors, 0 undefined references, 0 undefined citations.
  - 2 package warnings (`caption` document class override, `hyperref` invalid `\paperheight` zero).
  - 5 font shape substitution warnings (`TU/cmr/m/n`, `TU/cmr/bx/n`).
  - PyMuPDF physical layout scan across all 52 pages identifying 11 overflowing tables (with overflows up to $+131.8\,\mathrm{pt}$) and 5 large float placement white gaps ($122.5$--$188.8\,\mathrm{pt}$).
  - Inventory of custom macros, manual spacing hacks (`\vspace`), and TikZ micro-geometry defects.
- **Created**: [`CONTENT_FLAGS.md`](file:///c:/Journal_Paper/CONTENT_FLAGS.md) logging non-layout observations.
- **Created**: [`LAYOUT_STYLE.md`](file:///c:/Journal_Paper/LAYOUT_STYLE.md) establishing global layout and typesetting standards.
- **Captured**: Baseline visual snapshots of the 6 worst offending pages:
  - [`before_p29.png`](file:///c:/Journal_Paper/before_p29.png) (Table 4, overflow $+131.8\,\mathrm{pt}$)
  - [`before_p30.png`](file:///c:/Journal_Paper/before_p30.png) (Table 5, overflow $+129.8\,\mathrm{pt}$)
  - [`before_p33.png`](file:///c:/Journal_Paper/before_p33.png) (Table 6, overflow $+123.0\,\mathrm{pt}$)
  - [`before_p35.png`](file:///c:/Journal_Paper/before_p35.png) (Table 8, overflow $+129.0\,\mathrm{pt}$, gap $151.5\,\mathrm{pt}$)
  - [`before_p39.png`](file:///c:/Journal_Paper/before_p39.png) (Table 11, overflow $+128.6\,\mathrm{pt}$, gap $168.6\,\mathrm{pt}$)
  - [`before_p41.png`](file:///c:/Journal_Paper/before_p41.png) (Table 12, overflow $+31.5\,\mathrm{pt}$, 19-column collision)
- **Status**: STOPPED after Step 0 awaiting user confirmation before applying edits.



---

## Category 1: Preamble & Package Conflicts (2026-11-05)

- **`manuscript/main_ijprai.tex`**:
  - Defined explicit `\setlength{\paperheight}{11in}` and `\setlength{\paperwidth}{8.5in}` before loading `hyperref`, completely eliminating `Package hyperref Warning: Height of page (\paperheight) is invalid (0.0pt)`.
  - Removed conflicting `\usepackage{float}` package (which conflicted with `ws-ijprai` native float placement engine).
  - Explicitly configured `\usepackage[font=footnotesize,labelfont=bf]{caption}` alongside `\usepackage{subcaption}` to ensure standard caption font and leading across all figures and tables.
- **`manuscript/sections/13_declarations.tex`**:
  - Purged ad-hoc negative vertical space hacks (`\vspace{1pt}`).

---

## Category 2: Table Overhaul & Margin Containment (2026-11-05)

- **`manuscript/figures/src/tablestyle.tex`**:
  - Standardized table typography to 8.5 pt font on 10.5 pt leading (`\tablefontsize`, `\tableheaderfont`).
  - Standardized `\arraystretch` to 1.15.
  - Defined `C[1]` and `P[1]` fixed-width paragraph column types (`>{\centering\arraybackslash}p{#1}` and `>{\raggedright\arraybackslash}p{#1}`).
  - Standardized `\numstd` and `\bnumstd` using compact scriptscriptstyle math formatting (`$#1{\scriptscriptstyle\pm#2}$`) without bloated padding.
  - Standardized `\tablenote` format to clean `\textbf{Note:}` parbox without duplicate `Source / Note:` boilerplate.
- **`manuscript/sections/04_proposed_methodology.tex`**:
  - **Table 4 (`tab:head_layer_config`)**: Converted to `tabularx{\textwidth}{p{16pt} p{44pt} p{44pt} C{50pt} C{46pt} L}` with `\tabcolsep{1.8pt}`. Wrapped layer descriptions and states. Overflow reduced from $+90.0\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
- **`manuscript/sections/05_dataset_experimental_design.tex`**:
  - **Table 2 (`tab:dataset_counts`)**: Converted to `tabularx{\textwidth}{llYYYY}` with `\tabcolsep{4.0pt}`. Overflow reduced to **$0.0\,\mathrm{pt}$**.
  - **Table 3 (`tab:box_scale_stats`)**: Converted to `tabularx{\textwidth}{lccYYYY}` with `\tabcolsep{2.5pt}`. Overflow reduced to **$0.0\,\mathrm{pt}$**.
  - **Table 4 (`tab:related_datasets`)**: Converted to `tabular{p{54pt} p{110pt} C{36pt} C{28pt} C{44pt} C{38pt}}` with `\tabcolsep{2.0pt}`. Overflow reduced from $+131.8\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
  - **Table 5 (`tab:cross_dataset_specs`)**: Converted to `tabular{p{54pt} p{115pt} C{28pt} C{28pt} C{28pt} C{44pt}}` with `\tabcolsep{2.0pt}`. Overflow reduced from $+129.8\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
- **`manuscript/sections/07_results_comparative_analysis.tex`**:
  - **Table 6 (`tab:main_comparison`)**: Converted to `tabularx{\textwidth}{p{64pt} C{35pt} Y Y Y Y Y}` with `\tabcolsep{1.8pt}` and multi-line headers (`\shortstack`). Overflow reduced from $+123.0\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
  - **Table 7 (`tab:kshot_progression`)**: Converted to `tabularx{\textwidth}{p{84pt} c Y Y Y Y}` with `\tabcolsep{1.8pt}`. Overflow reduced from $+31.0\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
  - **Table 8 (`tab:per_class_metrics`)**: Converted to `tabular{p{72pt} C{38pt} C{38pt} C{38pt} C{38pt} C{38pt} C{38pt}}` with `\tabcolsep{2.0pt}` and clean `\cline` rules. Overflow reduced from $+129.0\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
  - **Table 9 (`tab:per_seed_extreme`)**: Converted to `tabularx{\textwidth}{l YYYYYYY}` with `\tabcolsep{2.0pt}` and multi-line headers. Overflow reduced from $+30.0\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
  - **Table 10 (`tab:cross_dataset_transfer`)**: Converted to `tabularx{\textwidth}{L YYY c}` with `\tabcolsep{3.0pt}`. Overflow reduced from $+121.3\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
- **`manuscript/sections/08_ablation_study.tex`**:
  - **Table 11 (`tab:ablation_matrix`)**: Converted to `tabularx{\textwidth}{l L Y Y Y Y c}` with `\tabcolsep{2.0pt}`. Overflow reduced from $+128.6\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.
- **`manuscript/sections/09_error_analysis_discussion.tex`**:
  - **Table 12 (`tab:confusion_matrices`)**: Rebuilt as 3 stacked panels ((a) Full-Data FRCNN, (b) TFA Baseline, (c) Extreme R-CNN) with 7 columns each under `tabularx{\textwidth}{l YYYYYY}` and `\tabcolsep{3.5pt}`. Eliminated awkward vertical `\rotatebox{90}` headers and text collisions. Overflow reduced from $+31.5\,\mathrm{pt}$ to **$0.0\,\mathrm{pt}$**.

---

## Category 3: Figure Micro-Geometry & TikZ Collisions (2026-11-05)

- **`manuscript/figures/src/figstyle.tex`**:
  - Re-proportioned `\drawUnifiedLegend`: narrowed total width to $14.3\,\mathrm{cm}$, adjusted text items to prevent right-edge cropping of "Change Marker" and "Defect Box".
- **`manuscript/figures/src/fig1_pipeline_overview.tex` (Fig. 10 in paper)**:
  - Rebalanced module $x$-coordinates across $x \in [1.25, 14.70]\,\mathrm{cm}$.
  - Anchored panel titles at `north west` (`(a) Base Pre-Training...`, `(b) Few-Shot Adaptation...`), completely eliminating right-margin clipping.
  - Increased clearance between `Decision Gate` and `Deploy TFA` to $0.80\,\mathrm{cm}$, preventing overlap with the "Pass" label.
  - Centered legend strip via `\drawUnifiedLegend{(0.8, 0.45)}`.
- **`manuscript/figures/src/fig2_proposed_extreme_rcnn.tex` (Fig. 2 in paper)**:
  - Shifted rightmost decoupled head blocks from $x = 13.85\,\mathrm{cm}$ to $x = 13.60\,\mathrm{cm}$, and output nodes from $x = 15.15\,\mathrm{cm}$ to $x = 14.80\,\mathrm{cm}$.
  - Rightmost label `$p_i(c)$` and `$b_i$` now terminate at $x \approx 15.40\,\mathrm{cm}$, safely inside the $16.0\,\mathrm{cm}$ bounding box with zero clipping.
- **`manuscript/figures/src/fig_supp1a_head_cls.tex` (Fig. 5a in paper)**:
  - Shifted Branch Title to $(5\mathrm{mm}, 49\mathrm{mm})$ and resized to $7.5\,\mathrm{pt}$, completely resolving the collision with the Triplet Loss box at $(63\mathrm{mm}, 44\mathrm{mm})$.
- **`manuscript/figures/src/fig_supp3b_triplet_after.tex` (Fig. 7b in paper)**:
  - Shifted anchor, positive, and negative node coordinates; repositioned "pull" and "push" labels clear of the node markers.
- **`manuscript/figures/src/fig_supp5_training_schedule.tex` (Fig. 9 in paper)**:
  - Lowered vertical positions to increase container title headroom, ensuring titles remain well below the $7.41\,\mathrm{cm}$ ceiling.
- **`fig3_loss_flow.tex`, `fig5_dataset_splits.tex`, `fig6_deployment_pipeline.tex`**:
  - Recompiled with centered `\drawUnifiedLegend{(0.8, 0.45)}`.
- All standalone TikZ PDFs recompiled via Tectonic and copied into `manuscript/figures/`.

---

## Category 4: Float Placement, Image Sizing & White Space (2026-11-05)

- **`manuscript/main_ijprai.tex`**:
  - Configured balanced float fractions:
    ```latex
    \renewcommand{\topfraction}{0.85}
    \renewcommand{\bottomfraction}{0.65}
    \renewcommand{\textfraction}{0.15}
    \renewcommand{\floatpagefraction}{0.80}
    \setcounter{topnumber}{3}
    \setcounter{bottomnumber}{2}
    \setcounter{totalnumber}{4}
    ```
- **`manuscript/sections/07_results_comparative_analysis.tex`**:
  - Resized Figure 12 (`fsod_kshot_benchmark.png`) from `0.46\linewidth` to `0.72\linewidth` ($3.6\,\mathrm{in}$ width).
- **`manuscript/sections/08_ablation_study.tex`**:
  - Resized Figure 13 (`fnr_ablation_comparison.png`) from `0.46\linewidth` to `0.72\linewidth` ($3.6\,\mathrm{in}$ width).
- **`manuscript/sections/09_error_analysis_discussion.tex`**:
  - Resized Figure 14 (`fig:confusion_plots`) subfigures from `0.36\textwidth` to `0.48\textwidth` with `\hfill`. Both confusion matrices now span the full text width ($2.4\,\mathrm{in}$ each), rendering all labels clearly legible.
  - Resized Figure 15 (`fig_qualitative_shaded.pdf`) and Figure 16 (`fig_qualitative_overlay.pdf`) from `0.55\textwidth` to `0.92\textwidth` ($4.6\,\mathrm{in}$ width), scaling up the 4-column inspection container grids by $1.67\times$ for clear visual inspection.

---

## Category 5: Typography & Escaping Verification (2026-11-05)

- Verified that all underscores in variable names, module names, and file references are either inside math mode (`\mathcal{L}_{\mathrm{hint}}`) or wrapped in `\texttt{...}`.
- Confirmed zero non-math unescaped underscores across all 13 section files.

---

## Final Verification Summary (2026-11-05)

- **Compilation**: Tectonic compiler, 0 fatal errors, 0 undefined citations, 0 undefined cross-references.
- **Physical Margin Scan (PyMuPDF across all 52 pages)**:
  - Target Text Block: $x \in [126.0, 486.0]\,\mathrm{pt}$ ($5.0\,\mathrm{in} / 360\,\mathrm{pt}$ width).
  - Margin violations $> 1.0\,\mathrm{pt}$: **EXACTLY 0 across all 52 pages**.
  - All 13 tables fit within 360 pt.
  - All 17 figures fit within 360 pt.
- **Scientific Integrity**:
  - **Zero numbers changed**.
  - **Zero claims modified**.
  - **Zero citation keys altered**.
- **Visual Verification**: All 52 pages rendered to 150 DPI PNGs in `renders_final/`. Before/after comparisons saved to `after_p17.png`, `after_p29.png`, `after_p30.png`, `after_p32.png`, `after_p33.png`, `after_p35.png`, `after_p39.png`, `after_p41.png`, `after_p44.png`, `after_p45.png`.
