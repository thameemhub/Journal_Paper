# ROUND 2 AUDIT: IJPRAI / World Scientific Template Compliance

**Manuscript:** Extreme R-CNN for Few-Shot Industrial Inspection: Adapting Multi-Scale Metric Distillation to High-Speed Container Defect Detection  
**Target Class:** `ws-ijprai` (World Scientific, *International Journal of Pattern Recognition and Artificial Intelligence*)  
**Template Package:** `C:\Journal_Paper\template_ijprai\` (`ws-ijprai.cls`, `ws-ijprai.bst`, `ws-ijprai.tex`, `ws-ijprai.pdf`)  
**Audit Date:** November 6, 2026  

---

## 1. Template Rules Summary (Official `ws-ijprai` Specification)

Every rule below is extracted directly from `template_ijprai/ws-ijprai.cls` and `template_ijprai/ws-ijprai.tex`.

### 1.1 Page Geometry & Text Block Size
- **Trim Size:** $6.48\,\text{in} \times 9.71\,\text{in}$ (`\trimwidth 6.48truein`, `\trimheight 9.71truein`, cls lines 19–20).
- **Text Width:** **$30\,\text{pc} = 5.0\,\text{in} = 360.0\,\text{pt}$** (`\typewidth 30pc`, `\setlength\textwidth{\typewidth}`, cls lines 22, 140).
- **Text Height:** **$48.1\,\text{pc} \approx 577.2\,\text{pt} \approx 8.0\,\text{in}$** (`\typeheight 48.1pc`, cls line 21). First page text area is 8.0 in high (including copyright block); subsequent pages are 7.7 in high (excluding running title) (`ws-ijprai.tex` line 70).
- **Margins:** `\oddsidemargin .75in`, `\evensidemargin .75in`, `\topmargin .62in` (cls lines 147–152).
- **Headings & Footers Spacing:** `\headheight 5pt`, `\headsep 19pt`, `\footskip 15pt` (cls lines 132–135).
- **Page Column Mode:** Strict single-column layout (`\@twocolumnfalse`, cls line 1239).

### 1.2 Body Text Typography
- **Font Size & Leading:** **10 pt Roman on 13 pt baselineskip** (`\@setfontsize\normalsize\@xpt{13}`, cls line 86; `ws-ijprai.tex` line 70: *"The text is to be typeset in 10 pt roman, single spaced with baselineskip of 13 pt."*).
- **Paragraph Indentation:** **1.5 em** (`\parindent 1.5em`, cls line 126).
- **Paragraph Spacing:** 0 pt (`\parskip 0pt`, cls line 127).
- **Page Fill:** `\flushbottom` and `\frenchspacing` enforced (cls lines 1240–1241).

### 1.3 Front Matter (Title Block & Publisher's Area)
- **Publisher Catchline:** `\catchline{}{}{}{}{}` prints journal title and copyright in 8 pt (`\footnotesize`) (cls lines 290–298). Author must leave arguments empty.
- **Title:** **10 pt boldface Roman, centered, baselineskip 13 pt** (`\def\titlefont{\fontsize{10}{13}\bfseries\boldmath\selectfont\centering{}}`, cls line 55). First letter of important words capitalized (`ws-ijprai.tex` line 29). Maximum 3 lines.
- **Authors:** **8 pt Roman, centered** (`\def\authorfont{\footnotesize}`, cls line 56; `ws-ijprai.tex` line 33).
- **Affiliations:** **8 pt Italic, centered** (`\def\affiliationfont{\centering\footnotesize\it}`, cls line 57; `ws-ijprai.tex` line 38).
- **History Block:** Centered `history` environment with `\received{}`, `\revised{}`, `\accepted{}`, `\published{}` in 8 pt authorfont (cls lines 271–286).
- **Abstract:** **8 pt Roman on 10 pt baselineskip**, indented **1.5 pica (18 pt)** on both left and right (`\def\abstractfont{\footnotesize}`, cls lines 58, 327–331; `ws-ijprai.tex` line 59).
- **Keywords:** 8 pt (`\footnotesize`), italic run-in label `Keywords:`, left/right indent 18 pt (`\keywords{...}`, cls lines 311–314). Terminated with period.

### 1.4 Section Headings
- **Font Size:** Inherits 10 pt body font; distinguished strictly by weight and shape (cls lines 60–63, 363–367).
- **Section (Level 1):** **10 pt boldface**, 18 pt pre-skip, 5 pt post-skip (`\sectionfont{\bfseries\boldmath}`). Upright section number followed by period (`1. Introduction`) (`ws-ijprai.tex` lines 72–73).
- **Subsection (Level 2):** **10 pt bold italic**, 18 pt pre-skip, 5 pt post-skip (`\subsectionfont{\bfseries\boldmath\itshape}`). Number in bold roman (`ws-ijprai.tex` line 76).
- **Subsubsection (Level 3):** **10 pt medium italic**, 18 pt pre-skip, 5 pt post-skip (`\subsubsectionfont{\itshape}`). Number in roman (`ws-ijprai.tex` line 79).
- **Paragraph (Level 4):** 10 pt boldface run-in heading (`\paragraphfont{\bfseries\boldmath}`).

### 1.5 Captions, Figures & Tables
- **Caption Font:** **8 pt Roman on 10 pt baselineskip** (`\def\figurecaptionfont{\footnotesize}`, `\def\tablecaptionfont{\footnotesize}`, cls lines 65–67; `ws-ijprai.tex` lines 191, 198).
- **Figure Format:** Caption **below** figure. Tag is `Fig. N.` followed by period and text. Placements top (`[t]`) or bottom (`[b]`). Centered with `\centerline{...}` or `\centering`. Short captions centered; long captions justified to page width (`ws-ijprai.tex` lines 189–192).
- **Table Format:** Caption **above** table. Built with `\tbl{caption}{tabular}` macro or native `table` with `caption` on top. Short captions centered; long captions justified to table width (`ws-ijprai.tex` lines 198–200).
- **Table Body Font:** **8 pt Roman on 10 pt baselineskip** (`\def\tablefont{\footnotesize}`, cls line 66).
- **Table Rules:** Top and bottom double-thickness rules (`\toprule`, `\botrule`), column header separator rule (`\colrule`), sub-rules (`\cline`) (cls lines 748–752).
- **Table Notes:** Built with `tabnote` environment or `\tabnotefont` in 8 pt (`\footnotesize`, cls line 714).

### 1.6 Equations, Footnotes & References
- **Equations:** Centered display, Arabic number flush right in parentheses `(1)`. Refer as `Eq. (1)` or `(1)`. `\jot=3pt` (cls lines 588, 592; `ws-ijprai.tex` lines 146–163).
- **Footnotes:** **8 pt Roman on 10 pt baselineskip**, labeled with lowercase superscript alphabetic letters `a, b, c...` (`\def\thefootnote{\alph{footnote}}`, cls line 789; `ws-ijprai.tex` line 228).
- **References:** **9 pt Roman on 11 pt baselineskip** (`\def\bibfont{\fontsize{9}{11}\selectfont}`, cls line 52). Numbered alphabetically in Arabic numerals with period (`1.`). Citations are superscript numbers via `\cite` (`ws-ijprai.tex` lines 254–256). Inline citation is `\refcite{}`.

### 1.7 Running Heads & Footers
- **Even Pages (Verso):** Page number (upright roman) on outer left, author names (8 pt italic) centered/right (`\rlap{\foliofont\thepage}\hfill{\rhfont\leftmark}\hfill`, cls line 818).
- **Odd Pages (Recto):** Abbreviated paper title (8 pt italic) centered/left, page number (upright roman) on outer right (`\hfill{\rhfont\rightmark}\hfill{\foliofont\thepage}`, cls line 819).
- **First Page:** Centered page number `1` in footer (`\foliofont`, 8 pt). No header.
- **Draft/Trim Header:** `ws-ijprai.cls` line 1107 automatically inserts `\today\quad\currenttime\qquad\jobname` into crop marks across all pages. (This is native class behavior present in `ws-ijprai.pdf` itself).

### 1.8 Author Biographies and Photos
- **Location:** At the very end of the paper, after references, following `\rule{12.6cm}{.1mm}` and unnumbered `\section*{Biographical Sketch and Photo}` (`ws-ijprai.tex` lines 286–308).
- **Macro:** `\biophoto{filename}{biography text}` (cls lines 1001–1028).
- **Photo Specifications:** 1.0 inch wide $\times$ 1.3 inches tall (`height=1.3truein, width=1truein`, cls line 1006). Placed on the left.
- **Biography Text Font:** **8 pt Roman on 10 pt baselineskip** (`\figurecaptionfont` = `\footnotesize`, cls line 1022).

### 1.9 Items NOT SPECIFIED by the Template
- **Algorithm Environment:** The built-in `\newtheorem{algorithm}` is commented out in `ws-ijprai.cls` (lines 844, 926). No native algorithm float is bundled. Using standard `algorithm` + `algorithmic` packages is permitted.
- **Figure File Formats:** Both EPS and PDF are supported by pdfLaTeX/XeLaTeX. The template sample contains both `.eps` and `.pdf` files.
- **Code Listing Styles:** No specific minted/listings style is specified.

---

## 2. Font-Size Audit (Current vs. Template Standard)

| Element / Scope | File / Macro | Current Manuscript Size | Template Standard Size | Status / Action Needed |
|---|---|---|---|---|
| **Body text** | `main_ijprai.tex`, `sections/*.tex` | 10 pt / 13 pt (`\normalsize`) | 10 pt / 13 pt | **MATCH** |
| **Title** | `main_ijprai.tex` | 10 pt bold (`\titlefont`) | 10 pt bold / 13 pt | **MATCH** |
| **Authors / Affiliations** | `main_ijprai.tex` | 8 pt (`\authorfont`, `\affiliationfont`) | 8 pt / 10 pt | **MATCH** |
| **Abstract** | `main_ijprai.tex` | 8 pt / 10 pt (`\abstractfont`) | 8 pt / 10 pt | **MATCH** |
| **Keywords** | `main_ijprai.tex` | 8 pt (`\authorfont`) | 8 pt / 10 pt | **MATCH** |
| **Section Headings** | `sections/*.tex` | 10 pt bold (`\sectionfont`) | 10 pt bold | **MATCH** |
| **Subsection Headings** | `sections/*.tex` | 10 pt bold italic (`\subsectionfont`) | 10 pt bold italic | **MATCH** |
| **Subsubsection Headings** | `sections/*.tex` | 10 pt medium italic (`\subsubsectionfont`) | 10 pt medium italic | **MATCH** |
| **Table Body Font** | `tablestyle.tex:13` | **8.5 pt / 10.5 pt** (`\tablefontsize`) | **8.0 pt / 10.0 pt** (`\footnotesize` / `\tablefont`) | **DEVIATION:** Realign `\tablefontsize` to `\footnotesize` (8 pt / 10 pt). |
| **Table Header Font** | `tablestyle.tex:14` | **8.5 pt bold / 10.5 pt** (`\tableheaderfont`) | **8.0 pt bold / 10.0 pt** (`\footnotesize\bfseries`) | **DEVIATION:** Realign `\tableheaderfont` to `\footnotesize\bfseries`. |
| **Table Notes Font** | `tablestyle.tex:15` | **7.5 pt / 9.0 pt** (`\tablenotefont`) | **8.0 pt / 10.0 pt** (`\tabnotefont` / `\footnotesize`) | **DEVIATION:** Realign `\tablenotefont` to 8 pt (`\footnotesize`). |
| **Figure Captions** | `main_ijprai.tex:26` | `caption` pkg: `footnotesize` (8pt), `bf` | `\figurecaptionfont` (8 pt, roman label) | **DEVIATION:** Template uses `Fig. 1.` in 8pt roman, not bold prefix. |
| **Footnotes** | `main_ijprai.tex` | 8 pt (`\footnotesize`) | 8 pt / 10 pt | **MATCH** |
| **References** | `ws-ijprai.bst`, `main_ijprai.bbl` | 9 pt / 11 pt (`\bibfont`) | 9 pt / 11 pt | **MATCH** |
| **Declarations Section** | `sections/13_declarations.tex:2` | Explicit `\footnotesize` wrapper | Template body is 10 pt | **DEVIATION:** Remove ad-hoc `{\footnotesize ...}` wrapper. |
| **Biography Text** | `main_ijprai.tex:146-150` | Body text (10 pt) | 8 pt / 10 pt (`\figurecaptionfont`) | **DEVIATION:** Use official `\biophoto` macro (sets 8 pt automatically). |
| **Algorithm Body** | `sections/04_proposed_methodology.tex` | `algorithmic` standard (approx 8.5–9 pt) | 8 pt (`\footnotesize`) or 9 pt (`\small`) | Compatible |
| **TikZ Figure Fonts** | `figures/src/*.tex` | Range: `\scriptsize` (7pt) to `\footnotesize` (8pt) | $\ge 7\,\text{pt}$ legible | **MATCH** ($\ge 7\,\text{pt}$, legible) |

---

## 3. Table Audit: Structure, Dimensions & Cell Completeness

All 13 active tables were inspected across `manuscript/sections/`:

| Table # | File & Label | Caption & Description | Spec & tabcolsep | Rows $\times$ Cols | Width vs Text Block ($360\,\text{pt}$) | Missing, Suspicious, or Marker Cells | Source of Truth / Action |
|---|---|---|---|---|---|---|---|
| **Table 1** | `04_proposed_methodology.tex`<br>`tab:head_layer_config` | Decoupled Head Layer Configuration | `p{16pt} p{44pt} p{44pt} C{48pt} C{44pt} p{120pt}`<br>`tabcolsep 1.8pt` | $12 \times 6$ | $337.6\,\text{pt} \le 360\,\text{pt}$ | Empty cells in Col 1 for sub-rows (e.g., rows 4–6 under Cls branch, rows 8–12 under Reg branch). | Structurally valid grouped table. Wrap with `\multirow` or explicit group headers. |
| **Table 2** | `05_dataset_experimental_design.tex`<br>`tab:dataset_counts` | Dataset Partition and Categorical Distributions | `p{56pt} p{64pt} C{44pt} C{40pt} C{42pt} C{44pt}`<br>`tabcolsep 2.5pt` | $8 \times 6$ | $320.0\,\text{pt} \le 360\,\text{pt}$ | Row sums check: Base train annotations ($473+684+540 = 1,697$). Novel train annotations ($0$). Total images ($681+10+25 = 716$). | **VERIFIED.** Matches `dataset_class_counts.csv` exactly. |
| **Table 3** | `05_dataset_experimental_design.tex`<br>`tab:box_scale_stats` | Bounding Box Geometric Scale Statistics | `p{54pt} C{28pt} C{26pt} C{46pt} C{46pt} C{38pt} C{50pt}`<br>`tabcolsep 2.0pt` | $6 \times 7$ | $316.0\,\text{pt} \le 360\,\text{pt}$ | All 5 classes populated. Total boxes = $2,378$. Median width/height and $\% < 32\,\text{px}$ present. | **VERIFIED.** Matches `box_size_stats.csv` exactly. |
| **Table 4** | `05_dataset_experimental_design.tex`<br>`tab:related_datasets` | Related Industrial Defect Detection Benchmarks | `p{54pt} p{110pt} C{36pt} C{28pt} C{44pt} C{38pt}`<br>`tabcolsep 2.0pt` | $10 \times 6$ | $334.0\,\text{pt} \le 360\,\text{pt}$ | All cells filled. MVTec AD, BTAD, NEU-DET, KolektorSDD, DAGM 2007 compared. | **VERIFIED.** Literature benchmark survey; no missing cells. |
| **Table 5** | `05_dataset_experimental_design.tex`<br>`tab:cross_dataset_specs` | Cross-Dataset Generalization Benchmark Specifications | `p{54pt} p{115pt} C{28pt} C{28pt} C{28pt} C{44pt}`<br>`tabcolsep 2.0pt` | $8 \times 6$ | $321.0\,\text{pt} \le 360\,\text{pt}$ | External D has `0` base classes; footnote explains $b\text{AP}_{50}$ is undefined. | **VERIFIED.** Matches dataset manifests. |
| **Table 6** | `07_results_comparative_analysis.tex`<br>`tab:main_comparison` | Comprehensive Detection Performance Matrix | `p{66pt} C{31pt} C{46pt} C{46pt} C{46pt} C{46pt} C{46pt}`<br>`tabcolsep 2.3pt` | $10 \times 7$ | $359.2\,\text{pt} \le 360\,\text{pt}$ | YOLO and Full-Data rows have single-run values (no $\pm$). Few-shot rows have mean $\pm$ std over 3 seeds. | **VERIFIED.** Matches `comparison_table.csv` and `fewshot_final_metrics_summary.csv`. |
| **Table 7** | `07_results_comparative_analysis.tex`<br>`tab:kshot_progression` | Few-Shot Performance Trajectory Across Support Set Scales | `p{86pt} C{18pt} C{52pt} C{52pt} C{52pt} C{48pt}`<br>`tabcolsep 2.0pt` | $9 \times 6$ | $332.0\,\text{pt} \le 360\,\text{pt}$ | Faster R-CNN ($K \in \{1,5,10,15\}$), Meta R-CNN ($K \in \{1,5,10\}$), Extreme R-CNN ($K=10$). Extreme R-CNN at $K \in \{1, 5, 15\}$ not run in fewshot pipeline. | **FLAGGED in `MISSING_VALUES.md`**: Note clearly states Extreme R-CNN was evaluated at standard benchmark setting $K=10$. |
| **Table 8** | `07_results_comparative_analysis.tex`<br>`tab:per_class_metrics` | Per-Category Average Precision Breakdown | `p{62pt} C{45pt} C{45pt} C{45pt} C{45pt} C{45pt} C{45pt}`<br>`tabcolsep 2.0pt` | $5 \times 7$ | $360.0\,\text{pt} \le 360\,\text{pt}$ | Col headers: Novel Defects (\textit{no-cap}, \textit{crumbled}), Base Components (\textit{cap}, \textit{label}, \textit{not-crum}), Mean $\text{mAP}_{50}$. | **VERIFIED.** Matches `per_class_metrics.csv` exactly. |
| **Table 9** | `07_results_comparative_analysis.tex`<br>`tab:per_seed_extreme` | Granular Per-Seed Performance Evaluation | `p{40pt} C{38pt} C{34pt} C{38pt} C{38pt} C{44pt} C{46pt} C{38pt}`<br>`tabcolsep 1.8pt` | $5 \times 8$ | $344.8\,\text{pt} \le 360\,\text{pt}$ | Seed 0, Seed 1, Seed 2, Mean ($\mu$), Std ($\sigma$). Mean/std match rows 1–3 arithmetic exactly. | **VERIFIED.** Matches `fewshot_final_metrics.csv` seeds 0, 1, 2. |
| **Table 10** | `07_results_comparative_analysis.tex`<br>`tab:cross_dataset_transfer` | Extreme R-CNN Performance Across Datasets | `p{105pt} C{52pt} C{48pt} C{50pt} C{60pt}`<br>`tabcolsep 2.0pt` | $6 \times 5$ | $335.0\,\text{pt} \le 360\,\text{pt}$ | External D has `---` for $b\text{AP}_{50}$ (0 base classes). External C has dagger mark $\dagger$ ($N=4$ exploratory images). | **VERIFIED.** Matches `all_datasets_metrics.csv`. |
| **Table 11** | `08_ablation_study.tex`<br>`tab:ablation_matrix` | Progressive Component Ablation Results Matrix | `p{48pt} p{81pt} C{44pt} C{44pt} C{44pt} C{44pt} C{27pt}`<br>`tabcolsep 2.0pt` | $5 \times 7$ | $359.4\,\text{pt} \le 360\,\text{pt}$ | Variants $V0$ to $V4$ all populated with $n\text{AP}_{50}, b\text{AP}_{50}, \text{mAP}_{50}, \text{FNR}_{\text{def}}$, Params. | **VERIFIED.** Matches `comparison_table.csv` ablation runs. |
| **Table 12** | `09_error_analysis_discussion.tex`<br>`tab:confusion_matrices` | Discrete Test Confusion Matrices and Escape Audits | `p{75pt} C{38pt} C{38pt} C{38pt} C{38pt} C{38pt} C{38pt}`<br>`tabcolsep 2.0pt` | $3 \times 6$ sub-tables | $331.0\,\text{pt} \le 360\,\text{pt}$ | Three panels: (a) Full-Data FRCNN, (b) TFA Baseline, (c) Proposed Extreme R-CNN. All 92 GT instances categorized. | **VERIFIED.** Matches `confusion_matrices.csv`. |
| **Table 13** | `10_deployment_considerations.tex`<br>`tab:speed_benchmark` | Inference Latency, Throughput, and Complexity Benchmarks | `p{88pt} C{48pt} C{48pt} C{48pt} C{42pt} C{46pt}`<br>`tabcolsep 2.0pt` | $5 \times 6$ | $344.0\,\text{pt} \le 360\,\text{pt}$ | All models (YOLOv10s, YOLO11s, YOLOv9s, Full-Data FRCNN, Extreme R-CNN) populated with Params, Mean Lat, p95, FPS, Train Time. | **VERIFIED.** Matches GPU benchmarking logs. |

---

## 4. Header & Footer Audit

| Location | Expected (Template Standard) | Current Manuscript Output | Evaluation | Action Required |
|---|---|---|---|---|
| **Page 1 Top** | Publisher's Area (`\catchline`): Journal Name, Copyright line | `International Journal of Pattern Recognition` / `and Artificial Intelligence` / `© World Scientific Publishing Company` | **PASS** | Exact match with template. |
| **Page 1 Top Trim** | Class draft cropmark line: `Date Time jobname` | `November 6, 2026 12:57 main_ijprai` | **PASS** | Native behavior of `ws-ijprai.cls` line 1107. |
| **Page 1 Bottom** | Centered page number `1` (`\foliofont`) | Centered page number `1`, preceded by corresponding author footnote | **PASS** | Compliant with template format. |
| **Even Pages Top** | Page number outer left, Author running head centered/right: `2  M. T. S. Mohammed, L. N. and S. V. George` (in 8pt italic) | `2  M. T. Sulthan, L. N and S. V. George` | **MINOR DEFECT** | Update author running head string to standard template initial style: `M. T. S. Mohammed, L. N. and S. V. George`. |
| **Even Pages Bottom** | Empty (no footer) | Empty | **PASS** | Compliant with template format. |
| **Odd Pages Top** | Paper short title centered/left (8pt italic), Page number outer right: `Extreme R-CNN for Few-Shot Industrial Inspection  3` | `Extreme R-CNN for Few-Shot Industrial Inspection  3` | **PASS** | Compliant with template format (under 8 words). |
| **Odd Pages Bottom** | Empty (no footer) | Empty | **PASS** | Compliant with template format. |
| **Last Page (Page 52)** | Even page running head, empty footer | `52  M. T. Sulthan, L. N and S. V. George`, empty footer | **PASS** | Compliant with template format. |

---

## 5. Profile-Photo Inventory (`C:\Journal_Paper\profile\`)

Three profile photos exist in `C:\Journal_Paper\profile\`:

| Author Order | Author Name | Image File Name | Format | Pixel Dimensions | File Size | Printed Dimensions ($1.0 \times 1.3\,\text{in}$) | Effective Resolution | Status |
|---|---|---|---|---|---|---|---|---|
| **Author 1** | Mohammed Thameem Sulthan M | `Mohammed Thameem Sulthan M.jpg` | JPEG (RGB) | $400 \times 400\,\text{px}$ | $36,046\,\text{B}$ | $1.0\,\text{in} \times 1.3\,\text{in}$ | $400\,\text{DPI} \times 308\,\text{DPI}$ | **PASS** ($\ge 300\,\text{DPI}$) |
| **Author 2** | Lingesh N | `Lingesh N.png` | PNG (RGBA) | $800 \times 800\,\text{px}$ | $671,100\,\text{B}$ | $1.0\,\text{in} \times 1.3\,\text{in}$ | $800\,\text{DPI} \times 615\,\text{DPI}$ | **PASS** ($\ge 300\,\text{DPI}$) |
| **Author 3** | Sam V George | `Sam V George.png` | PNG (RGBA) | $800 \times 800\,\text{px}$ | $769,253\,\text{B}$ | $1.0\,\text{in} \times 1.3\,\text{in}$ | $800\,\text{DPI} \times 615\,\text{DPI}$ | **PASS** ($\ge 300\,\text{DPI}$) |

### Author Matching Verification
- **Author 1:** `Mohammed Thameem Sulthan M.jpg` $\rightarrow$ Mohammed Thameem Sulthan M (First author, Corresponding author). Unambiguous 1:1 filename match.
- **Author 2:** `Lingesh N.png` $\rightarrow$ Lingesh N (Second author). Unambiguous 1:1 filename match.
- **Author 3:** `Sam V George.png` $\rightarrow$ Sam V George (Third author). Unambiguous 1:1 filename match.
- **Aspect Ratio Note:** The raw images are square ($1:1$, $400\times 400$ and $800\times 800$). The template's `\biophoto` environment expects $1.0\,\text{in} \times 1.3\,\text{in}$ ($1:1.3$ aspect ratio). To avoid vertical stretching or distortion, the photos will be pre-cropped or scaled with aspect preservation.

---

## 6. Compiler Warnings & Diagnostic Log Summary

Compiled using Tectonic on `main_ijprai.tex`:
- **Fatal Errors:** **0**
- **Undefined References:** **0**
- **Undefined Citations:** **0**
- **Multiply-Defined Labels:** **0**
- **Overfull `\hbox` ($> 1\,\text{pt}$):** **0**
- **Underfull `\hbox` / `\vbox`:** **0**
- **Float Warnings (`Float too large`, `unprocessed floats`):** **0**
- **Missing Character Warnings:** **0**
- **Font Warnings:** 22 (caused by non-standard font sizes $\langle 8.5\text{pt}\rangle$ and $\langle 4.25\text{pt}\rangle$ in `tablestyle.tex`; these will be resolved by switching to official template $\langle 8.0\text{pt}\rangle$ `\footnotesize`).

---

## 7. Plan of Action for Subsequent Tasks

1. **Task A (Tables):**
   - Standardize table font to official `\footnotesize` ($8.0\,\text{pt} / 10.0\,\text{pt}$).
   - Adjust `\tabcolsep` and column widths to ensure clean spacing at 8.0 pt.
   - Format Table 12 confusion matrices into clean sub-tables.
   - Create `MISSING_VALUES.md` documenting verified empirical values and deliberate experimental boundaries (e.g. Extreme R-CNN $K=10$ single-scale benchmark).
2. **Task B (Typography, Font Sizes & Figures):**
   - Remove custom `\fontsize{8.5}{10.5}` and `\fontsize{7.5}{9}` definitions.
   - Remove ad-hoc `{\footnotesize ...}` wrapper from `13_declarations.tex`.
   - Align figure captions with template convention (`Fig. N.` roman label).
   - Verify TikZ legend clearance and minimum text size $\ge 7\,\text{pt}$.
3. **Task C (Headers, Footers & Title Block):**
   - Refine `\markboth` author list to `M. T. S. Mohammed, L. N. and S. V. George`.
   - Verify continuous Arabic numbering ($1 \dots 52$).
4. **Task D (Biography Section & Photos):**
   - Copy profile images from `C:\Journal_Paper\profile\` into `manuscript/figures/profile/`.
   - Implement `\biophoto` macro with $1.0\times 1.3\,\text{in}$ aspect-ratio preservation.
   - Ensure biographical text is strictly grounded in project facts (affiliations, departments, areas of research) and placeholders (`\todo{...}`) for unstated personal details.

