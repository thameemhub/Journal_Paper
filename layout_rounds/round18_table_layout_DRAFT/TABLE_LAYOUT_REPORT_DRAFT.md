# Reusable table layout: build and test report (DRAFT 2026-11-16)

**The new macros are not applied to any results table.** They are not loaded by the paper at all. `manuscript_r17_DRAFT\` and `manuscript\` have no changes (`git status` clean: r17 at d2ab51f, manuscript at 6670b5e), so Tables 6-13, their captions and notes, and every sentence quoting a table value are byte-identical.

## Files

| File | What |
|---|---|
| `layout_tools/table_layout_DRAFT.tex` | The macros (prefix `\tlay`, column types `T`, `N`). No package beyond `array` and `booktabs`; nothing installed. |
| `layout_tools/table_layout_USAGE_DRAFT.md` | Usage, with a text-column example and a mean ± std example. |
| `layout_tools/make_table_layout_test.py` | Builds the test file. Tables 1-5 are copied verbatim from r17; the NEW versions are converted mechanically (column spec, `\shortstack` headers turned into wrapping text, numeric cells wrapped in `\tlaynum`). No cell text was retyped. |
| `layout_tools/check_table_layout.py` | Checks the rendered PDFs, renders PNGs and comparison sheets. |
| `test_table_layout_DRAFT.tex` / `.pdf` | Test file and pdfLaTeX output (13 pages: OLD and NEW Tables 1-5, then placeholders P-A, P-B, P-C). |
| `tectonic/test_table_layout_DRAFT.pdf` | Tectonic output. |
| `CHECKS_DRAFT.md` | Per-page check results for both engines. |
| `png/` | 150 dpi crops of every page and `compare_*.png` (old layout left, new macros right). |

## What the macros do

- `tlaybody` environment: template table size (`\footnotesize`, 8/10 pt), booktabs rules, one padding for all tables (3 pt per side, 6 pt between columns, none at the outer edges), no `\resizebox`/`\scalebox`. It measures the table and writes the width to the log, with a warning if it exceeds the 360 pt text block.
- `T{w}` text columns: fixed width, ragged right, wrapping, hyphenation off, so words are never split.
- `N{w}{i}{d}` numeric columns: every number is built from fixed boxes (integer part right-aligned, point, decimals left-aligned) measured on bold digits, so decimal points align across normal and bold rows. A wrong number of decimals or too many integer digits gives a log warning.
- `\tlayms{m}{s}` / `\tlaymsb`: mean ± std in one unbreakable box, with a fixed 1.33 pt gap on each side of ±.
- `\tlayhead` header style; headers wrap inside the column width. Caption above (class default).
- `\tlaynote`: note at exactly the table's measured width, bold "Note:", flush left (the Tables 1-5 note style).
- The class's `\sloppy` sets `\hfuzz=\maxdimen` inside floats, which hides every overfull box. Each `T`/`N` cell switches the warning back on locally, so a column that is too narrow is always reported. Without this, the first test run reported 0 overfull boxes although "Branch" stuck out of its column by 6.7 pt.

## Results

Builds: pdfLaTeX and Tectonic both exit 0 with **0 errors, 0 undefined references, 0 overfull boxes**.

| Test table | Width (TeX log) | Chars outside column | ± split | Hyphen at line end | Decimal alignment | Result |
|---|---|---|---|---|---|---|
| NEW Table 1 (layer configuration) | 360.0 pt | 0 | 0 | 0 | no decimals | PASS |
| NEW Table 2 (dataset counts) | 360.0 pt | 0 | 0 | 0 | no decimals | PASS |
| NEW Table 3 (box statistics) | 360.0 pt | 0 | 0 | 0 | ≤ 0.016 bp | PASS |
| NEW Table 4 (related benchmarks) | 360.0 pt | 0 | 0 | 0 | no decimals | PASS |
| NEW Table 5 (cross-dataset specs) | 360.0 pt | 0 | 0 | 0 | no decimals | PASS |
| P-A placeholder, std 8 pt | **377.5 pt** | 0 | 0 | 0 | ≤ 0.21 bp | too wide |
| P-B placeholder, std 7 pt | **369.5 pt** | 0 | 0 | 0 | ≤ 0.14 bp | too wide |
| P-C placeholder, std 7 pt + header "Modules" | 360.0 pt | 0 | 0 | 0 | ≤ 0.14 bp | PASS |

Same results under Tectonic, where the decimal spread is 0.000 bp everywhere. Full tables: `CHECKS_DRAFT.md`.

How each check works: the column boundaries come from each table's own column spec, and every glyph on the page must lie inside its column (never in the gap), within 0.3 bp. Every ± must have a digit within 4 bp on both sides on the same baseline. No line in a text column may end with a hyphen. Within each numeric column, the decimal points of the mean and of the std must each sit at one x position (tolerance 0.25 bp). Rule length must not exceed 360 pt (= 358.65 bp in PDF units).

Decimal tolerance, stated plainly: TeX places the boxes identically, and Tectonic measures 0.000. pdfLaTeX shows a drift of up to 0.21 bp (0.07 mm) along the bold row only, growing from left to right. This comes from pdfTeX rounding glyph positions for Latin Modern Bold, not from the layout. It is less than half a pixel at 150 dpi, which is why the tolerance is 0.25 bp rather than 0.05.

### Old vs new, Tables 1-5

![Table 1](png/compare_tab_head_layer_config.png)
![Table 2](png/compare_tab_dataset_counts.png)
![Table 3](png/compare_tab_box_scale_stats.png)
![Table 4](png/compare_tab_related_datasets.png)
![Table 5](png/compare_tab_cross_dataset_specs.png)

What changes visibly: every table now uses the full 360 pt (the old ones measure 292-347 pt in the pdfLaTeX test), and every column has the same padding. In Table 4 the old layout hyphenates "Multi-/subset" and "Multi-/class" across lines; the new one does not. Headers wrap without `\shortstack`. Table 3's numbers and units line up on the decimal point.

### Placeholder (ablation-shaped) tables

![P-A](png/p11_NEW_P_A_std_8_pt.png)
![P-B](png/p12_NEW_P_B_std_7_pt.png)
![P-C](png/p13_NEW_P_C_std_7_pt_short_header.png)

All values are `0.000 ± 0.000` and marked PLACEHOLDER in the caption and note. Row labels and module text follow the ablation table so that the wrapping is tested at real length.

## Finding: an ablation-shaped table does not fit 5 in at full size

With Table 11's columns (Variant, Active Architectural Modules, four mean ± std columns, Params), the minimum widths are fixed by content that cannot shrink: a bold mean ± std needs 55 pt, the bold header word "Architectural" needs 57.5 pt (no word splitting), "Variant" needs 32 pt and "Params" 32 pt. That adds up to **377.5 pt at full size**, against a 360 pt text block. With the std at 7 pt it is still **369.5 pt**. Only P-C fits (360 pt): the std at 7 pt *and* the header shortened to "Modules". Its rows then run four to five lines.

So the regenerated Table 11 (and Table 6, which has five mean ± std columns) needs a choice from you. None is applied:

1. **Std at 7 pt and the header "Modules"** (P-C). Fits; tall rows. Changes header wording.
2. **Let the table run into the margin** by about 18 pt. Not recommended: it breaks the template's text block.
3. **Restructure:** for example, move the module descriptions into the note and keep only short labels (V0-V4) in the table. That frees about 60 pt, enough for full-size std. Changes the table's content layout.
4. **Turn the table sideways** (landscape page). Fits easily; one page turned.

## Other findings

- **The paper's pdfLaTeX PDF contains two Type 3 (bitmap) fonts.** They are the typewriter font behind `\texttt{cls_head}`, `reg_head`, `bbox_pred`, `cls.fc1` and similar, on pages 14, 15 and 44 of `Journal_Final_Version_paper.pdf`. Cause: the preamble sets `\renewcommand{\rmdefault}{lmr}` (line 90) but no typewriter default, so under T1 encoding pdfLaTeX falls back to bitmap EC fonts (TinyTeX has no cm-super). Many journal preflight checks flag Type 3 fonts. **Proposed fix (not applied; it is a paper source change):** add `\renewcommand{\ttdefault}{lmtt}` after line 90. Latin Modern Typewriter is already in TinyTeX (`lmtt8.pfb`, `lmtt10.pfb`) and has the same metrics as the current typewriter font, so no reflow is expected. This would need a build and integrity check after applying. The Tectonic PDF is not affected.
- The test file copies the paper's preamble font line (`\rmdefault{lmr}`) so it uses the same fonts. Without it, pdfLaTeX also set the body text in bitmap fonts.

## Not done (out of scope)

The macros are not inserted into the paper, and no results table, caption, note or sentence was edited.
