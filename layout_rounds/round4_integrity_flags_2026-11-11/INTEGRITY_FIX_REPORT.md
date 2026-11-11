# Integrity-flag fix report (Flag 1 fixed, Flag 2 held)

Date: 2026-11-11. Follows `INTEGRITY_DIAGNOSIS.md` in this folder.

## Result

| | Before | After |
|---|---|---|
| **Flag 1, hidden text:** white or near-white characters (luminance > 0.9) | 38 (p. 10: 30; pp. 19, 22, 23, 42: 2 each) | **0** |
| Render-mode-3 (invisible) characters | 0 | 0 |
| Characters under 3 pt | 0 | 0 (smallest 4.5 pt) |
| Off-page or clipped characters | 0 | 0 |
| Characters covered by a later shape or image | 0 | 0 |
| **Flag 2, replaced characters** | not changed | not changed (held) |
| Pages | 48 | 48 |

Both extraction tools (PyMuPDF and pdfminer) give the same numbers. Raw output: `extract_after/analysis_after.txt`.

**PDF to re-upload to the checker:** `manuscript\build_rewritten\main_ijprai_rewritten.pdf` (copy in this folder: `main_ijprai_rewritten_AFTER_flag1_2026-11-11.pdf`). Flag 1 should clear. Flag 2 will most likely still be raised, because nothing was changed for it.

## Flag 1: what was changed

One file, `manuscript/figures/src/figstyle.tex` (manuscript commit `118ad65`). No figure source file and no section file was edited.

**Colours (line 41 became lines 41–43):**

```
-\definecolor{cMarkerRed}{RGB}{200, 40, 40}      % Change marker fill
+\definecolor{cMarkerRed}{RGB}{200, 40, 40}      % Change marker outline
+\definecolor{cMarkerFill}{RGB}{252, 228, 228}  % Change marker fill (light red)
+\definecolor{cMarkerText}{RGB}{90, 18, 18}     % Change marker label (very dark red)
```

**Shared style (old lines 137–142, now 139–151):**

```
-    change_marker/.style={
-        circle, fill=cMarkerRed, text=white,
-        line width=0pt, inner sep=0pt,
-        minimum size=4.5mm,
-        font=\fontsize{8.9}{9.6}\selectfont\bfseries
-    },
+    change_marker_base/.style={
+        circle, draw=cMarkerRed, fill=cMarkerFill, text=cMarkerText,
+        line width=0.5pt, inner sep=-0.177pt, outer sep=0.25pt,
+        font=\fontsize{8.9}{9.6}\selectfont\bfseries
+    },
+    change_marker/.style={
+        change_marker_base,
+        minimum size=4.5mm-0.5pt
+    },
```

**Second size (old lines 224–229, now 233–236):**

```
-    change_marker_h/.style={
-        circle, fill=cMarkerRed, text=white,
-        line width=0pt, inner sep=0pt,
-        minimum size=3.8mm,
-        font=\fontsize{8.9}{9.6}\selectfont\bfseries
-    },
+    change_marker_h/.style={
+        change_marker_base,
+        minimum size=3.8mm-0.5pt
+    },
```

The label is now very dark red (RGB 90/18/18, luminance 0.13) on a pale red disc (RGB 252/228/228) with a 0.5 pt red outline. The outline is drawn inside the old disc. The `inner sep` and `minimum size` adjustments exist only for that: they keep the outer diameter, the centre and the connector anchor points where they were. Font, font size and label strings are unchanged. The labels are ordinary text: nothing was outlined, hidden or added.

**Figures rebuilt (six, with Tectonic):** Fig. 2 `fig2_proposed_extreme_rcnn`, Fig. 3 `fig3_change_map`, Fig. 8 `fig3_loss_flow`, Fig. 10 `fig1_pipeline_overview`, Fig. 11 `fig5_dataset_splits`, Fig. 17 `fig6_deployment_pipeline`. No other figure PDF was touched. The previous PDFs are kept in `manuscript/figures/old_pdf_before_2026-11-11_markers/`. The "Cn Change Marker" legend entry in Figs. 8, 10, 11 and 17 is kept, restyled.

### Nothing moved

Each rebuilt figure was compared with its previous PDF (`extract/figure_compare_after.txt`):

| Figure | Text objects | Strings, fonts, sizes | Largest text shift | Largest shape-edge shift | Recoloured labels |
|---|---|---|---|---|---|
| Fig. 2 | 35 → 35 | identical | 0.015 pt | 0.066 pt | C1 C2 C3 C4 C5 C7 Cn |
| Fig. 3 | 32 → 32 | identical | 0.000 pt | 0.066 pt | C1–C7, Cn |
| Fig. 8 | 57 → 57 | identical | 0.000 pt | 0.066 pt | Cn |
| Fig. 10 | 34 → 34 | identical | 0.000 pt | 0.066 pt | Cn |
| Fig. 11 | 33 → 33 | identical | 0.000 pt | 0.066 pt | Cn |
| Fig. 17 | 42 → 42 | identical | 0.000 pt | 0.066 pt | Cn |

The 0.066 pt is the marker disc edge itself; no other shape moved by more than 0.02 pt. In Fig. 2 the two group titles "Student Stream" and "Decoupled Heads" moved by 0.015 pt, because their dashed frames are fitted around the markers.

Whole document, old PDF against new PDF (`extract/compare_before_after.txt`): text strings, fonts, sizes and positions are identical on all 48 pages; 19 text objects changed colour (white → dark red); rendered pixels differ only on pages 10, 19, 22, 23 and 42, and only inside the marker discs.

### Legibility

Marker labels are 7.0 pt bold sans on the page, as before. Checked in `png_after/fig2_300dpi.png`, `png_after/fig3_300dpi.png`, `png_after/legends_p19_p22_p23_p42_250dpi.png` and the 120 dpi page renders. All labels read clearly.

One wording point for you: the Fig. 2 caption says "Red markers (C1–C7)". The markers are still red (red ring, pale red disc), so I left the caption alone.

## Flag 2: held

Nothing in the text, math or fonts was changed for Flag 2. The non-ASCII inventory and the font list of the new PDF are identical to the diagnosis (53 code points, 565 characters). Safe items done:

| Item | Status |
|---|---|
| pdfLaTeX-only block (`iftex`, then `cmap`, `\input{glyphtounicode}`, `\pdfgentounicode=1` inside `\ifPDFTeX`) | Added at `main_ijprai_rewritten.tex` lines 3–11, directly after `\documentclass`. |
| Effect on the Tectonic build | None. The log shows `iftex.sty` loaded and neither `cmap` nor `glyphtounicode`. Page count 48, text layer identical apart from the marker colours. |
| Effect under pdfLaTeX | **Not tested.** pdfLaTeX is not installed here. |
| `OVERLEAF_TEST.md` | Written, in this folder. |
| `AUTHOR_QUESTIONS.md` | Item I1 added as open: flag 2 details from the checker not yet available. |
| `ffi` ligature | Not switched off. Finished PDF not modified. |

The block adds no font or encoding package, so it does not conflict with `ws-ijprai` or `\rmdefault{lmr}`. I did not add `\usepackage[T1]{fontenc}`; whether the accented reference names need it under pdfLaTeX is one of the checks in `OVERLEAF_TEST.md`.

**Greek math symbols (left as they are).** All are in math mode. In a similarity checker's text layer they can appear glued to their Latin subscripts, as mixed Greek and Latin tokens such as `ηhead`, `ρbase`, `γconf`, `αc`, `βEMA`, `λd`, `θbase` (about 70 tokens).

| Symbol | Code point | Count | Pages |
|---|---|---|---|
| α | U+03B1 | 2 | 12, 28 |
| β | U+03B2 | 3 | 12, 27, 28 |
| γ | U+03B3 | 11 | 7, 8, 22, 28, 36, 37, 42 |
| η | U+03B7 | 12 | 16, 20, 21, 27, 28, 34 |
| θ | U+03B8 | 19 | 6, 7, 19, 20, 21, 22 |
| λ | U+03BB | 38 | 3, 9, 10, 11, 16, 17, 19, 20, 21, 22, 28, 34, 35, 43 |
| ρ | U+03C1 | 1 | 7 |
| σ | U+03C3 | 7 | 12, 25, 28, 32 |
| τ | U+03C4 | 3 | 7 |
| µ (from `\mu`) | U+00B5 | 2 | 25, 32 |

**Still present, as decided:** the `ffi` mapping (8 words extract with U+FB00) and the unmapped display operators (26 characters). When the checker shows the pages, count and characters for Flag 2, I will match them against these three candidates and report before changing anything.

## Verification

| Check | Result |
|---|---|
| Tectonic build | exit 0, 0 errors, 48 pages |
| Undefined references or citations | 0 |
| Warnings | 2, the same two as before the change (log diff is empty) |
| Figure, table, equation and section numbering | unchanged against the baseline label list |
| Page count and float positions | unchanged; no float moved |
| Value-integrity script, whole paper | PASS (`integrity_after_flag1.txt`) |
| Tables 6–13 and Figs. 12–16 in source | all 13 byte-identical |
| `ws-ijprai.cls`, `ws-ijprai.bst` | not edited |
| Text layer re-extracted | 0 white, 0 render-mode-3, 0 under 3 pt, 0 off-page, 0 clipped, 0 covered |
| Rendered-ink test | the same 13 thin strokes (`–`, `—`, `−`, `=`) as in the diagnosis fail at 200 dpi and were shown visible at 600 dpi; no hidden glyph |
| Visual check at 120 dpi | 16 diagram and figure pages rendered to `png_after/` (pp. 8, 10, 13, 14, 16, 18, 19, 20, 22, 23, 31, 35, 38, 39, 40, 42), with the matching `png_before/` set |

On the visual check: I looked at page 10 and at enlarged crops of every restyled marker. The other 11 pages in the set are pixel-identical to the previous build, and the remaining four differ only inside the legend marker disc, so I did not inspect each of those by eye.

## Housekeeping

- A mistyped path during the build check created an extra folder, `C:\Journal_Paper$R` (literally, with the dollar sign), next to the project folder. It holds copies of two files that are also in this round folder (`integrity_after_flag1.txt` and `png\flag1_after_p10.png`). The tool blocked me from removing it. It is safe to delete by hand.
- `integrity_compare_pdfs.py` prints a Python shutdown error after its last line of output. The comparison output is complete.
- New scripts: `layout_tools/rebuild_marker_figs.py`, `layout_tools/integrity_compare_pdfs.py`.

## What you do next

1. Upload `manuscript\build_rewritten\main_ijprai_rewritten.pdf` to the checker. Note whether Flag 1 is gone and what Flag 2 shows (pages, count, characters).
2. Run `OVERLEAF_TEST.md` and send back the results listed in its last section.
