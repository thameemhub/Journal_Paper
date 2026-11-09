# Layout audit (Step 0, report only, no edits)

**File audited:** `manuscript/main_ijprai_rewritten.tex` + `manuscript/sections_rewritten/`. Build: Tectonic 0.15, exit 0, 47 pages, git `9075888`.
**Renders:** `layout_png/before/pNN.png` at 120 dpi, covering pages 1–3, 8, 9, 11–13, 15–17, 19, 20, 22–26, 42, 46 and 47.
**Diagnostic build:** `layout_tools/diag_overfull.py`. It builds a temporary copy with box warnings re-enabled, then deletes the copy (see §7).
**Scope:** Tables 1–5, running heads and first page, fonts and spacing, non-result diagrams (Figs. 1–11 and 17), biography. Tables 6–13 and Figs. 12–16 are out of scope. Problems noticed there are listed in `OUT_OF_SCOPE_NOTES.md` only.

## Most important findings

1. **Bold and italic are missing from the entire PDF** (all text outside the figures).
   - The class sets `\renewcommand{\rmdefault}{cmr}` (`ws-ijprai.cls:83`). Tectonic runs XeTeX, whose TU encoding has no `cmr` bold or italic shapes. The log shows `Font shape TU/cmr/bx/n undefined`, `TU/cmr/m/it undefined` and `TU/cmr/bx/it undefined`, all substituted.
   - Result: the body text uses only `LMRoman10-Regular`, so section headings (class `\sectionfont` = `\bfseries`), `\textbf`, `\textit{no-cap}`, table headers (`\tableheaderfont` = bold), "Note:", and the italic running heads (`\rhfont` = `\itshape`) all print upright and regular. Example: `layout_png/before/p25.png`, where "5.4. Support Set Construction…" is not bold and "(no-cap)" is not italic.
   - This is an engine problem, not a template rule. A pdfLaTeX build would render correctly, but pdfLaTeX is not installed.
   - Fix options are in the questions at the end.
2. **Every page carries a draft stamp** at the top left: "November 9, 2026 14:49 main\_ijprai\_rewritten".
   - It comes from the class's `\cropmarks`, which prints `\wsdraftnote` (`ws-ijprai.cls:1107–1113`).
   - The official template PDF shows the same stamp ("November 27, 2025 16:29 ws-ijprai"), so this is class behaviour.
   - The earlier humanized version suppressed it with `\def\wsdraftnote{}`; the rewritten file does not.
3. **All diagrams print at 79% of their drawn size.**
   - Every diagram PDF is drawn on a 453.5 pt (6.3 in) canvas and included at `width=\textwidth` (360 pt).
   - Labels drawn at 5–6 pt print at 4.0–4.8 pt, and even 8 pt labels print at 6.3 pt, below the about 7 pt minimum in Task C.
4. **Tables 1, 4 and 5 have cell collisions.** All five tables fit the 360 pt block; the problems come from individual columns that are too narrow (§2).
5. **Paper size differs from the template.** The manuscript forces US Letter (`\paperheight 11in`, `\paperwidth 8.5in`, lines 19–21, commented "per template sample"). The class defaults to `a4paper` (`ws-ijprai.cls:34`), and the template PDF is A4 (8.27 × 11.69 in). The template sample `.tex` sets no paper size.

## 1. Template rules (`ws-ijprai.cls`, `ws-ijprai.tex`, `ws-ijprai.pdf`)

| Element | Template rule | Source |
|---|---|---|
| Text block | `\typewidth` 30 pc = 360 pt = 4.98 in; `\typeheight` 48.1 pc; margins .75 in; `\topmargin` .62 in | cls:21–22, 140–152 |
| Body | 10/13 pt (`\normalsize`) | cls:86 |
| Title | 10/13 pt bold, centred | cls:55; sample: "Typeset the title in 10 pt Roman, boldface" |
| Authors, affiliation, abstract, dates | `\footnotesize` (8/10 pt); affiliation italic | cls:56–59 |
| Section / subsection / sub-subsection | bold / bold italic / italic; sub-subheadings capitalized on the first word only | cls:60–62; sample l.79 |
| Figure caption | 8/10 pt, below the figure, "Fig. N." | cls:65; sample l.191 |
| Table and table caption | 8/10 pt; caption centred above, set with `\tbl{caption}{tabular}`; rules `\toprule`, `\colrule`, `\botrule` | cls:66–67, 671–678, 748–751; sample l.198–220 |
| Table note | `tabnote` environment, 8 pt, set to the *table's* width, label "*Note*:" in italic, flush left | cls:711–722; sample l.222 |
| Footnotes | 8 pt, lowercase roman superscripts | sample |
| References | 9/11 pt (`\bibfont`), numbered | cls:52, 981 |
| Running heads | `headings` style. Even pages: page number, then `\leftmark` (authors). Odd pages: `\rightmark` (short title), then page number. `\rhfont` = `\footnotesize\itshape`. Title head no more than eight words. | cls:806–812, 1237; sample l.19 and §"Running Heads" |
| First page | `plain` style, folio 8 pt centred at the foot; `\catchline{}{}{}{}{}` publisher's block; `history` block with "(Day Month Year)" placeholders | cls:241, 271, 290, 796–802; sample l.23 |
| Draft stamp | `\cropmarks` prints `\wsdraftnote` (date, time, jobname) on every page; present in the official template PDF | cls:1107–1152 |
| Biography | `\section*{Biographical Sketch and Photo}` after a rule; `\biophoto{file}{text}` macro: 2.3 in minipage, photo 1.0 × 1.3 in via `wrapfig`, text 8/10 pt; sample places two biographies side by side | cls:1001–1028; sample l.285–310 |
| Global spacing | the class sets `\sloppy` globally (`\hfuzz=\maxdimen`, `\vfuzz=\maxdimen`) and `\hbadness=\vbadness=12000` | cls:1242–1245 |

## 2. Tables 1–5

Width is the sum of the `p{}`/`C{}` widths plus 2 × `\tabcolsep` × number of columns. Every table renders at 8 pt through `\tablefontsize` = `\footnotesize`, which matches the template table size.

| | Table 1 `tab:head_layer_config` (p.15) | Table 2 `tab:dataset_counts` (p.24) | Table 3 `tab:box_scale_stats` (p.24) | Table 4 `tab:related_datasets` (p.25) | Table 5 `tab:cross_dataset_specs` (p.26) |
|---|---|---|---|---|---|
| Source | 04:L134–160 | 05:L21–43 | 05:L51–70 | 05:L94–115 | 05:L123–141 |
| Spec | `p{16}p{44}p{44}C{48}C{44}p{120}`, `\tabcolsep` 1.8 pt | `p{56}p{64}C{44}C{40}C{42}C{44}`, 2.5 pt | `p{54}C{28}C{26}C{46}C{46}C{38}C{50}`, 2.0 pt | `p{54}p{110}C{36}C{28}C{44}C{38}`, 2.0 pt | `p{54}p{115}C{28}C{28}C{28}C{44}`, 2.0 pt |
| Width vs 360 pt | 337.6 pt, fits (22 pt spare) | 320.0 pt, fits | 316.0 pt, fits | 334.0 pt, fits | 321.0 pt, fits |
| Overfull boxes | 0 (diagnostic build) | 0 | 0 | 0 | 0 |
| Caption | `\caption{}` above, centred, title case | same | same | same | same |
| Rules | booktabs `\toprule`/`\midrule`/`\bottomrule` (the class's `\colrule`/`\botrule` are not used) | same | same | same | same |
| Note | custom `\tablenote{}`: `\parbox{\linewidth}`, i.e. full text width, not table width; "**Note:**" intended bold (prints regular, see finding 1); the template uses `tabnote` at table width with italic "*Note*:" | same | same | same | same |
| Placement | `[!htbp]` | `[!t]` | `[!t]` | `[!t]` | `[!htbp]` |

**Visible defects (from the PNGs):**
- **Table 1** (`p15.png`):
  - The "Branch" and "Layer" headers overlap ("BrandLayer"). Column 1 is 16 pt; "Branch" needs about 24 pt at 8 pt.
  - "Hypersphere" runs into "Non-parametric".
  - "Act. / Norm", "12,544 → 1024" and "Linear / None" wrap inside 44–48 pt columns.
  - "Frozen V0–V1; Trainable V2–V4" breaks after "V2–", leaving "V4" alone on the next line in six rows, so row heights are uneven.
  - The `\multirow` labels "Cls" and "Reg" are vertically centred correctly.
  - Header row is not bold (finding 1).
- **Table 2** (`p24.png`): no collisions. Numbers are centred, not decimal-aligned, but every column has the same digit count, so it reads cleanly. The "—" cells in "Role in FSOD" for the total rows are intentional.
- **Table 3** (`p24.png`): no collisions. Numeric columns are centred, so `81.0 px`/`201.0 px` and `9.7%`/`25.3%` are not decimal-aligned. Each column keeps one decimal place consistently.
- **Table 4** (`p25.png`):
  - "KolektorSDD2" (about 56 pt) is wider than its 54 pt column and touches "Commutator".
  - "150,000+" overflows the 28 pt "Images" column and touches "Mask,".
  - Text in the 110 pt "Domain / Inspection Focus" column is justified, giving stretched word gaps ("Industrial objects & surface", "Electronics, packaging, me-chanical") and a hyphenation.
  - "surface" sits close to "73 classes".
  - The "Defect Types" and "Annotation Type" cells wrap unevenly ("Mask, / Label", "Multi- / subset").
- **Table 5** (`p26.png`):
  - The justified "Domain" column hyphenates "in-spection", "deforma-tion" and "sort-ing", with stretched gaps.
  - "Primary Line" fills its 54 pt column and nearly touches "Industrial".
  - The headers "Base Classes", "Novel Classes" and "Images" are spaced unevenly.
  - The header "Licence" uses British spelling. It is a table cell, so it is frozen and listed in `TABLE_FLAGS.md`.
- **All five tables:**
  - The note spans the full 360 pt while the tables are 316–338 pt wide, so notes stick out past the table rules on both sides (visible in Tables 2–5).
  - No ± values occur in Tables 1–5.
  - No bold "best value" cells.

## 3. Font and size overrides in the in-scope parts

| Location | Override | Template size | Status |
|---|---|---|---|
| `main_ijprai_rewritten.tex:26` | `\usepackage[font=footnotesize,…]{caption}` | captions 8 pt (match) | The caption package warns "Unknown document class… standard defaults will be used", so it replaces the class's own caption formatting |
| `figures/src/tablestyle.tex` | `\arraystretch` 1.15; global `\tabcolsep` 2.5 pt; `\tablefontsize` = `\footnotesize` | 8 pt (match) | |
| 04:L139 (Table 1) | `\tabcolsep` 1.8 pt | n/a | too tight for this table |
| 05:L26, L56, L99, L128 (Tables 2–5) | `\tabcolsep` 2.5 / 2.0 / 2.0 / 2.0 pt | n/a | inconsistent across the five tables |
| `tablestyle.tex` `\numstd`, `\bnumstd` | `\scriptscriptstyle` ± (5 pt) | n/a | used only in Tables 6–11 (out of scope) |
| `main_ijprai_rewritten.tex:140–188` (biography) | `\vspace*{-0.1in}`, `\vspace*{10pt}`, `\vspace*{14pt}` ×2, `\vspace{0pt}` ×6, `\hfill` ×3, `\noindent` ×4, `\figurecaptionfont\baselineskip=10pt` | biography text 8/10 pt (match) | manual spacing; the class's `\biophoto` macro is not used |
| `main_ijprai_rewritten.tex:133–134` | `\noindent` on the ORCID lines | n/a | the template sample does the same |
| 06:L8 | `\noindent\textbf{Potential Representation Leakage Disclosure:}` | n/a | a run-in heading |
| Figure sources (`figures/src/*.tex`, `figstyle.tex`) | `\fontsize{6}{6.5}` … `\fontsize{8.5}{10}` | n/a | final printed sizes after the 0.79 scale are in §5 |
| Running text | no `\tiny`, `\scriptsize`, `\small`, `\large`, `\resizebox` or `\scalebox` in Sections 1–6, 10–12 | n/a | |

## 4. Headers, footers and first page

| Page | What it shows (`p01.png`, `p02.png`, `p03.png`, `p47.png`) | Against the template |
|---|---|---|
| All pages | draft stamp "November 9, 2026 14:49 main\_ijprai\_rewritten" at the top left | the template PDF also shows its stamp; decision needed (Q2) |
| 1 | catchline block "International Journal of Pattern Recognition / and Artificial Intelligence / © World Scientific Publishing Company"; title (not bold, finding 1); three authors with affiliations and e-mails; `history` block with four "(Day Month Year)" placeholders; abstract (175 words); keywords (5); corresponding-author footnote; folio "1" centred at the foot | layout matches the template. The history placeholders are the template's publisher area and stay. Title and affiliation bold/italic are missing (finding 1). |
| 2 (even) | "2  M. T. S. Mohammed, L. N. and S. V. George" | format matches (page number, then authors), but the font is upright, not italic. The author abbreviations need confirming: "Mohammed Thameem Sulthan M" → "M. T. S. Mohammed" and "Lingesh N" → "L. N." look inconsistent (Q4). |
| 3 (odd) | "Extreme R-CNN for Few-Shot Industrial Inspection  3" | format matches; 6 words (≤ 8); upright, not italic |
| 47 (last, odd) | running head and page "47"; biography | page numbers are continuous from 1 to 47 |
| Packages | no `fancyhdr` and no `geometry`. `hyperref` is loaded with border options as in the template sample. Paper size is forced to Letter (finding 5). | |
| Leftovers | no Taylor & Francis items found. `\todo` is defined (line 34) and used once (06:L8, in `\texttt`). | |

## 5. Non-result diagrams (Figs. 1–11, 17)

The final printed size of each label is its native size × 0.79 (every diagram is drawn 453.5 pt wide, or 217.7 pt for the 0.48-width subfigures, then scaled to fit).

| Figure (file) | Smallest label at print | Visible defects |
|---|---|---|
| Fig. 1 `fig1_faster_rcnn_baseline` | 4.8 pt | many labels below 7 pt |
| Fig. 2 `fig2_proposed_extreme_rcnn` (`p09.png`) | 4.0 pt | the "RoI" pentagon label is clipped ("Ro"); the "p_i(c)" and "b_i" outputs are clipped at the right edge; "Teacher Stream", "Student Stream" and "Decoupled Heads" print at about 5 pt |
| Fig. 3 `fig3_change_map` (`p11.png`) | 4.8 pt | row labels "Faster R-CNN" / "Extreme R-CNN" at about 5 pt; "Dual-Branch Backbone" and "Base-Gated Distill" touch their box borders; the faded "No Metric Branch" boxes are low contrast |
| Fig. 4a/b `fig_supp4a/4b` | 4.8 pt | below 7 pt |
| Fig. 5a/b `fig_supp1a/1b` | 4.0 pt | below 7 pt |
| Fig. 6a/b `fig_supp2a/2b` | 6.0 / 4.0 pt | below 7 pt |
| Fig. 7a/b `fig_supp3a/3b` | 4.0 pt | below 7 pt |
| Fig. 8 `fig3_loss_flow` | 4.4 pt | below 7 pt |
| Fig. 9 `fig_supp5_training_schedule` | 5.6 pt | below 7 pt |
| Fig. 10 `fig1_pipeline_overview` (`p22.png`) | 4.4 pt | in the shared legend, "Pairwise Metric" runs into the Cn marker, "Change Marke[r]" is clipped by the "Defect Box" swatch, and "Trainable" touches the arrow; the "Pass" label touches "Deploy TFA"; the red dashed "Fail" path runs through the "(b) Few-Shot Adaptation" title text |
| Fig. 11 `fig5_dataset_splits` | 4.4 pt | below 7 pt |
| Fig. 17 `fig6_deployment_pipeline` (`p42.png`) | 4.4 pt | same legend overlaps as Fig. 10. The legend also lists items not drawn in this figure (Frozen, Trainable, Pairwise Metric, Change Marker, Defect Box); that is content, so it is not changed. The "Timeout" label sits on the dashed arrow. |

All TikZ sources exist in `manuscript/figures/src/`. Fixing the sizes means redrawing each diagram on a 360 pt (or 172.8 pt for subfigures) canvas, so it is included at scale 1.0, and moving the overlapping legend entries. Text stays the same.

## 6. Photos

| File in `C:\Journal_Paper\profile\` | Author (by filename) | Format | Pixels | dpi tag | Already prepared copy (`manuscript/main_ijprai/`) | Effective dpi at 1.0 × 1.3 in |
|---|---|---|---|---|---|---|
| `Mohammed Thameem Sulthan M.jpg` | Author 1 | JPEG RGB | 400 × 400 | none | `author1_sulthan_1x13.jpg`, 307 × 400 | 307 (just above 300) |
| `Lingesh N.png` | Author 2 | PNG RGBA | 800 × 800 | none | `author2_lingesh_1x13.png`, 615 × 800 | 615 |
| `Sam V George.png` | Author 3 | PNG RGBA | 800 × 800 | none | `author3_george_1x13.png`, 615 × 800 | 615 |

- All three filenames identify their author unambiguously, and none is missing.
- The biography section already exists (main lines 144–191) with these three photos at 1.0 × 1.3 in, cropped without distortion (`p47.png`). It fits on one page with no split.
- It is built from manual minipages, not the class's `\biophoto`.
- Photos are in colour; the template says "only black and white" photographs are acceptable for figures.
- **Biography text:** the degrees, prizes, patents, ISRO project work, publication record and research interests are credited in `BIOGRAPHY_REPORT.md` to the authors' LinkedIn profiles and patent records, which are not saved in the project. Under Task E's rule these facts are not verifiable from project material (Q5).

## 7. Errors and warnings

- **Normal build:** 0 errors; 0 undefined references or citations. Warnings:
  - 7 × `algorithm.sty`/`algorithmic.sty` font
  - Tectonic `.bbl` consistency notes
  - "TeX rerun seems needed, stopping at 6 passes"
  - 4 font-shape substitutions (finding 1)
  - `wrapfig` "document class" notice
  - the caption package "Unknown document class" warning
  - 3 BibTeX "empty volume" warnings (protected `.bib`)
- **Overfull and underfull boxes:**
  - The normal log reports none, but only because the class sets `\sloppy` globally.
  - The diagnostic build (`\hfuzz=0.5pt`, `\hbadness=10000`) finds **0 overfull \hbox and 0 underfull \hbox in the whole paper**.
  - It does report four overfull \vbox per page (726.25 pt, 622.01 pt, 24.0 pt and 0.63 pt "too high", 45 times each). They come from the class's output and crop-mark routine, are hidden by the class's `\vfuzz=\maxdimen`, and have no visible effect.
- **Floats:** no "Float too large" warnings. Several floats use `[!t]`/`[!htbp]`; the class default is `tbp`.
- **Missing characters:** none.
- **Pagination seen in renders:** large gaps below floats on pp. 9, 11 and 42 (about 6–10 lines below the figure before the next heading); no orphaned headings in the pages rendered.

## Questions before Task A
1. **Missing bold and italic (finding 1).** Choose one:
   - (a) add `\renewcommand{\rmdefault}{lmr}` in the preamble. Latin Modern is the scalable Computer Modern, and this restores bold and italic under Tectonic without editing the class. **Recommended.**
   - (b) install a TeX distribution and build with pdfLaTeX.
   - (c) leave it, accepting that the PDF you share has no bold or italic.
2. **Draft stamp.** Suppress it with `\def\wsdraftnote{}` (as the earlier version did), or keep it because the official template shows it?
3. **Paper size.** Keep Letter, or drop lines 19–21 and use the class default A4, as in the template PDF?
4. **Running head.** Confirm the even-page author string. Currently "M. T. S. Mohammed, L. N. and S. V. George". Is "M" the surname of Author 1, and "N" of Author 2?
5. **Biography.** Task E's rule would turn the LinkedIn-sourced facts (degrees, prizes, patents, ISRO project, publications, interests) into `\todo{author to supply}`. Do you confirm the current text as the authors' own (then I keep it and only fix layout), or should I apply the rule? Also: switch to the class's `\biophoto` macro, or keep the current minipage layout?
6. **Diagrams.** Redrawing 16 TikZ figures at native text width is the largest task. Do all of them, or start with Figs. 2, 10 and 17, which have the visible overlaps and clipping?
