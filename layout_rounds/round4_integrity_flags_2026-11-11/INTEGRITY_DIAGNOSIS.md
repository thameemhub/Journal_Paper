# Integrity-flag diagnosis (Step 1, report only)

Date: 2026-11-11. No manuscript file was edited. No build was run.

**PDF examined:** `manuscript/build_rewritten/main_ijprai_rewritten.pdf`, 48 pages, built 2026-11-09 with Tectonic 0.15.0 (XeTeX + xdvipdfmx). It is byte-identical (MD5 `e3632f91…`) to `layout_rounds/round6_status_2026-11-09/main_ijprai_rewritten_2026-11-09.pdf`. I assumed this is the file that was uploaded to the checker. `manuscript/main_ijprai_rewritten.pdf` in the manuscript root is a different, older file; if that one was uploaded instead, tell me.

**Tools:** PyMuPDF 1.27.2 (`get_texttrace`, `get_drawings`, `get_bboxlog`), pdfminer.six 20251107 through pdfplumber 0.11.8, and `pdftotext` (xpdf 4.00, which has no `-bbox` option, so it was used for text and code points only). 98,567 characters (PyMuPDF) / 98,275 (pdfminer; it does not report spaces the same way).

**Folder name:** you asked for `round4_integrity_flags_2026-11-xx`. A `round4_floats_2026-11-09` already exists and the rounds run to 6; the new folder has a different name, so nothing is overwritten.

Raw outputs are in `extract/`; scripts are `layout_tools/integrity_*.py`.

## Summary

| Flag | Finding | Confidence |
|---|---|---|
| Hidden text | The only white or near-white text in the document is the change-marker labels: 38 characters, 30 of them on page 10. Nothing else qualifies as hidden by any test. | Cause confirmed. Which 14 of the 30 the checker counted is not certain (see 1.3). |
| Replaced characters | No Cyrillic and no Greek in prose anywhere. Three things in the text layer could trigger a mixed-alphabet detector: (a) 70 tokens where a Greek math symbol is glued to a Latin subscript (`ηhead`, `ρbase`, `γconf` …); (b) 8 words where the `ffi` ligature extracts as U+FB00 + `i` (`diﬀiculties`); (c) 26 large math operators with no Unicode mapping. | Candidates identified. I cannot tell which one the checker counted without the panel details you left blank. |

## 1. Hidden-text candidates, whole document

### 1.1 Results of each test

| Test | PyMuPDF | pdfminer |
|---|---|---|
| Fill luminance > 0.9 (non-space) | **38** | **38** |
| Render mode 3 (invisible) or any mode other than fill | 0 (all 98,567 are mode 0) | n/a |
| Opacity < 1 | 0 | n/a |
| Font size < 3 pt | 0 (smallest is 4.5 pt, 89 math sub-subscripts) | 0 |
| Outside the page box | 0 | 0 |
| Clip-text or ignore-text operators | 0 | n/a |
| Text drawn before an opaque vector fill that covers it | 0 | n/a |
| Text drawn before an image that covers it | 0 (13 images in the document) | n/a |
| Optional-content (layer) text | 0 | n/a |
| Rendered-ink test: glyph box at 200 dpi must contain its fill colour and a contrasting pixel | 13 of 98,274 failed at 200 dpi; all 13 are thin strokes (`–`, `—`, `−`, `=`) and all 13 pass at 600 dpi. No hidden glyphs. | |

### 1.2 The 38 white characters

All are `LMSans10-Bold`, 7.01 pt on the page, fill RGB (1, 1, 1), drawn on a filled red circle (`cMarkerRed`, RGB 200/40/40). They are visible in the render.

| Page | Figure | Text objects | Chars | Source |
|---|---|---|---|---|
| 10 | Fig. 2 | `C2` `C7` `C1` `C5` `C3` `C4` and legend `Cn` | 14 | `figures/src/fig2_proposed_extreme_rcnn.tex` L22, 28, 44, 64, 92, 104, 140 |
| 10 | Fig. 3 | `C1` … `C7` and legend `Cn` | 16 | `figures/src/fig3_change_map.tex` L93, 98, 103, 108, 113, 118, 123, 133 |
| 19 | Fig. 8 | legend `Cn` | 2 | `fig3_loss_flow.tex` L97 → `\drawUnifiedLegend`, `figstyle.tex` L298 |
| 22 | Fig. 10 | legend `Cn` | 2 | `fig1_pipeline_overview.tex` L81 → same macro |
| 23 | Fig. 11 | legend `Cn` | 2 | `fig5_dataset_splits.tex` L89 → same macro |
| 42 | Fig. 17 | legend `Cn` | 2 | `fig6_deployment_pipeline.tex` L93 → same macro |

Every marker is exactly 2 characters. The colour comes from two style definitions in `figures/src/figstyle.tex`:

- L137–142 `change_marker/.style={circle, fill=cMarkerRed, text=white, …}` (used by the shared legend, L298)
- L224–229 `change_marker_h/.style={circle, fill=cMarkerRed, text=white, …}` (used by Figs. 2 and 3)

The figures are compiled separately to PDF and included with `\includegraphics`, so the fix in Step 2 means editing `figstyle.tex` and rebuilding six figure PDFs.

### 1.3 Does the white-on-red hypothesis hold, and why only one page?

The hypothesis holds for the cause: white-filled text is the only hidden-text signal in the file, and page 10 is where it is concentrated.

The count does not settle which set was flagged. Page 10 holds 30 white characters, not 14. Two subsets are exactly 14:

- Fig. 2: six markers plus `Cn` = 14 (your hypothesis).
- Fig. 3: the row `C1C2C3C4C5C6C7` = 14 (pdfminer returns it as one run of 14).

Your note that red marks appear over "Teacher" and "Sample" points to Fig. 2. In the content stream the order is `Input Image`, `C2`, `Sample Synthesis`, `C7`, `Teacher Backbone`, `Student Backbone`, `C1`. A viewer that shows flagged characters in reading order would place `C2` and `C7` next to "Sample" and "Teacher". That is my inference from the stream order, not something I can verify from the checker.

I cannot explain from the PDF why the checker would count Fig. 2 and skip Fig. 3: the same style, font, size and colour are used in both. Pages 19, 22, 23 and 42 hold a single 2-character `Cn` each, which a checker with a minimum run length would ignore. The fix in Step 2 removes all 38, so the open question does not change the fix.

### 1.4 Other figures with the same marker style

Figs. 8, 10, 11 and 17 contain the marker only in the legend. None of those four diagrams contains a C-marker, so their legends explain a symbol the figure does not use. Removing that legend entry would change visible content, so it is listed in section 6 for your decision.

## 2. Stray or overlapping text in Fig. 2

Fig. 2 has 35 text objects (full list with coordinates in `extract/fig2_text_objects.txt`). Result:

- **Overlapping text objects: 0.** No two text boxes intersect.
- **Duplicate text objects (same string at the same origin): 0.**
- **Text under another shape: 0.**
- **Over "Teacher Backbone" (x 240–276, y 185–201) and "Sample Synthesis" (x 174–208, y 232–247): nothing.** The nearest objects are marker `C7` at (186–195, 218–226), 6 pt above "Sample", and `C2` at (144–153, 211–218). No marker sits near "Teacher Backbone".

| Text | Position (pt, page 10) | Fill | Note |
|---|---|---|---|
| Teacher Stream / Student Stream / Decoupled Heads | (282,160) / (346,241) / (415,163) | grey 0.36 | group titles |
| Input Image | (126,262) | dark grey | |
| Sample Synthesis | (174,232)–(208,247) | black | two lines |
| Teacher Backbone, Teacher FPN | (240,185), (292,185) | black | |
| Student Backbone, Student FPN, RPN Module | (240,275), (292,275), (340,275) | black | |
| Hint Loss, FC Head, Conv Head, Triplet Loss | (287,237), (410,237), (406,279), (404,198) | black | |
| RoI | (377,279)–(390,286) | green | see below |
| p_i(c), b_i | (464,236), (464,279) | dark grey | math, 7.1 / 4.7 pt |
| C2, C7, C1, C5, C3, C4 | (144,211) (186,218) (254,260) (330,219) (452,221) (455,183) | **white** | on red circles |
| Legend: Frozen, Trainable, Data Flow, Loss Link, Cn, Change Marker, Defect Box | y 316–323 | black; `Cn` **white** | |

Two visual points, not integrity findings: the "RoI" label is as wide as its pentagon and touches its edges, and in Fig. 3 the row title "Proposed" ends about 1 pt from the "Dual-Branch Backbone" box. Fig. 3 also has 0 overlaps and 0 duplicates.

## 3. Non-ASCII inventory, whole document

53 distinct code points, 565 characters (PyMuPDF). pdfminer and pdftotext agree on every entry except U+FFFD (see 3.4). Full listing with context is in `extract/analysis_before.txt`, section H.

### 3.1 Greek letters

All Greek is set in math mode with the Computer Modern math italic fonts (`CMMI5–10`). **Greek in prose or captions outside math: 0. Cyrillic: 0. Mathematical alphanumerics (U+1D400–1D7FF): 0.**

| Code point | Symbol | Count | Pages | Latin look-alike? |
|---|---|---|---|---|
| U+03B1 | α | 2 | 12, 28 | yes (a) |
| U+03B2 | β | 3 | 12, 27, 28 | weak (B) |
| U+03B3 | γ | 11 | 7, 8, 22, 28, 36, 37, 42 | yes (y) |
| U+03B7 | η | 12 | 16, 20, 21, 27, 28, 34 | yes (n) |
| U+03B8 | θ | 19 | 6, 7, 19, 20, 21, 22 | no |
| U+03BB | λ | 38 | 3, 9, 10, 11, 16, 17, 19, 20, 21, 22, 28, 34, 35, 43 | no |
| U+03C1 | ρ | 1 | 7 | yes (p) |
| U+03C3 | σ | 7 | 12, 25, 28, 32 | weak (o) |
| U+03C4 | τ | 3 | 7 | weak (t) |
| U+00B5 | µ (micro sign, from `\mu`) | 2 | 25, 32 | yes (u) |

Total 98. The occurrences on pages 32 (σ, µ), 34 and 35 (λ, η), 36 and 37 (γ) fall in or next to the protected Tables 6–13 and Figs. 12–16 region. They are listed only.

### 3.2 Mixed-alphabet tokens

A homoglyph detector looks for a word that mixes Latin letters with letters from another alphabet. The text layer has no space between a math symbol and its subscript, so these appear as single words:

| Token as extracted | Count | Pages | Source form |
|---|---|---|---|
| `λd`, `(λd`, `λd,`, `(λd=10)` | 22 | 3, 9, 10, 11, 16, 17, 19–22, 28, 34, 35, 43 | `\lambda_d` |
| `λt`, `(λt`, `λt,` | 16 | 3, 9, 10, 11, 19, 20, 22, 28, 34 | `\lambda_t` |
| `ηhead`, `ηbody`, `ηbase` (with brackets) | 11 | 16, 20, 21, 27, 28, 34 | `\eta_{\mathrm{head}}` etc. |
| `θbase`, `fθ`, `fθ∗`, `M(θ)`, `Mstudent(θ∗)`, `∇θLtotal` | 12 | 6, 7, 19–22 | `\theta_{\mathrm{base}}`, `f_\theta` … |
| `γconf` (pdftotext also gives `γc∗onf` for γ*conf) | 4–9 | 7, 8, 22, 28, 36, 37, 42 | `\gamma_{\mathrm{conf}}` |
| `αc` | 2 | 12, 28 | `\alpha_c` |
| `βEMA` | 1 | 27 | `\beta_{\mathrm{EMA}}` |
| `ρbase` | 1 | 7 | `\rho_{\mathrm{base}}` |

About 70 tokens. The ones a detector is most likely to read as a disguised Latin word are `ηhead`/`ηbody`/`ηbase` (looks like n…), `ρbase` (p…), `γconf` (y…), `αc` (ac) and `βEMA`. All are ordinary math notation and are legitimate. Per your rule 4 they are not to be changed without approval.

### 3.3 Ligatures

| Code point | Count | Pages | Words |
|---|---|---|---|
| U+FB00 `ﬀ` | 8 | 2, 12, 20 (×2), 26, 28, 48 (×2) | di**ﬀi**culties, insu**ﬀi**cient, coe**ﬀi**cient, su**ﬀi**ciently, o**ﬀi**cial, e**ﬀi**ciency, a**ﬀi**liated ×2 |

This is a font-mapping error from the build engine. The `ffi` glyph in Latin Modern Roman carries the ToUnicode entry `<007B> → U+FB00 U+0069` (`ﬀ` + `i`). The other ligatures map correctly to plain letters: `ff → f f`, `ffl → f f l`, `fi → f i`, `fl → f l`. So only words containing `ffi` are affected, and they extract as a word with a presentation-form character in the middle. Searching or copying "difficulties" from the PDF fails. This is a genuine "replaced character" in the text layer, even though the page looks correct.

### 3.4 Unmapped glyphs

| Code point | Count | Pages | What it is |
|---|---|---|---|
| U+FFFD (PyMuPDF) | 26 | 6, 7, 8, 12, 13, 17 (×12), 18, 19, 27, 43 | Large operators and delimiters from `CMEX10`/`CMEX9`: display `\sum`, `\bigcup`, `\widetilde`, big brackets and norm bars |

The same glyphs come out of pdfminer as ASCII letters and signs taken from the raw character code: `\sum → P`, `\bigcup → [`, `\widetilde → e`, a big bracket `→ #`, and `(cid:13)` for the tall norm bars. Example on page 6: `Dsupport=[c∈C` and page 13: `Synthesized Canvas eX`. Three embedded `CMEX` subsets have no ToUnicode map at all, and the one that has a map does not cover these glyphs. A checker could count these as wrong characters.

### 3.5 Special spaces, hyphens and dashes

| Code point | Count | Class | Comment |
|---|---|---|---|
| U+2013 en dash | 71 | dash | page ranges, `V0–V4`, references |
| U+2014 em dash | 3 | dash | Table on p. 24 (×2), one reference title |
| U+2212 minus | 7 | math | |
| U+00A0, U+00AD, U+2009, U+2010–2012, U+2015, zero-width | 0 | | none present |

### 3.6 Other

| Group | Code points (count) |
|---|---|
| Accented Latin in references (correctly encoded) | á U+00E1 (2), č U+010D (4), Š U+0160 (1), ž U+017E (1) |
| Typographic punctuation | ’ U+2019 (10), “ U+201C (1), ” U+201D (1), © U+00A9 (1), • U+2022 (6) |
| Math accents extracted as spacing characters | ˆ U+02C6 (14, from `\hat`), ˜ U+02DC (2, from `\tilde`), U+0338 (1, from `\neq`) |
| Math operators and relations | ± (120), × (54), ∈ (39), ∥ (18), ∗ (14), ≤ (12), → (7), ≥ (6), · (5), ← (4), ∼ (4), ∇ (3), ⊤ (3), ℓ (3), ∅ (2), ∪ (2), ⊖ (2), ⊗ (2), and one each of ∀ ∃ ∩ ∑ √ ≪ ⊂ ⇒ |

None of these is a Latin look-alike from another alphabet. `ℓ2-norms` is counted by a strict detector as mixed (letter-like symbol plus Latin), 3 occurrences on pages 14, 15, 17.

### 3.7 Source files

The active sources (`main_ijprai_rewritten.tex`, 13 section files, 19 figure/style files, `references.bib`, the `.bbl`) contain **zero** non-ASCII bytes. Every non-ASCII character in the PDF is produced by a LaTeX command, not typed or pasted.

## 4. Source cause for each class of finding

| Finding | Cause | File and line |
|---|---|---|
| 38 white characters | `text=white` in the two marker styles | `figures/src/figstyle.tex` L138 and L225 |
| Marker instances | `\node[change_marker_h] … {\textsf{Cn}}` and the shared legend | `fig2_proposed_extreme_rcnn.tex` L22–140; `fig3_change_map.tex` L93–133; `figstyle.tex` L298 |
| Greek in the text layer | `\lambda`, `\eta`, `\theta`, `\gamma`, `\alpha`, `\beta`, `\rho`, `\sigma`, `\tau`, `\mu` in math mode; the engine maps the CM math glyph names to the Greek block | section files 01–10 and the figure sources; no text-mode Greek package is loaded |
| Glued tokens such as `ηhead` | A subscript carries no space in the text layer. Normal for any LaTeX PDF. | all `X_{\mathrm{…}}` constructs |
| `ﬀi` for `ffi` | xdvipdfmx (inside Tectonic 0.15.0) writes a wrong ToUnicode entry for the Latin Modern `f_f_i` glyph. Latin Modern is in use because of `\renewcommand{\rmdefault}{lmr}`. | `main_ijprai_rewritten.tex` L77; engine behaviour |
| Unmapped big operators | Type 1 `CMEX` fonts embedded by xdvipdfmx without usable ToUnicode entries for the extension glyphs | engine behaviour; any display `\sum`, `\bigcup`, `\widetilde`, `\Big\|` |
| µ as U+00B5 | Glyph name `mu` maps to the micro sign in the Adobe glyph list | `\mu` on pp. 25, 32 |

Not found anywhere in the sources: `\phantom` text tricks, `\tiny` text, opacity settings on text, `\textcolor{white}`, text-mode Greek, `fontspec`, `unicode-math`, `babel`, `cmap`, `glyphtounicode`.

## 5. Engine comparison

**pdfLaTeX is not installed on this machine** (no `pdflatex`, no TeX Live or MiKTeX on the path; only `working/tectonic_bin/tectonic.exe`). I could not compare text layers between engines. What can be said from the build configuration:

- The preamble loads neither `cmap` nor `glyphtounicode`, and no `fontenc`. Under pdfLaTeX the body would be Latin Modern in OT1 encoding. In OT1 the accented reference names (Božič, Skočaj, Dollár, Šela) are built from a letter plus a separate accent glyph and usually extract as `Boˇziˇc`. Ligature and big-operator extraction would depend on the PDF reader's glyph-name fallback.
- The six figure PDFs were built with Tectonic and are embedded as they are, so the white marker text is present with either engine.

What to test in Overleaf (compiler set to pdfLaTeX), on a copy of the project:

1. Compile once without changes and confirm it builds and has the same page count.
2. Download the PDF, copy these strings out of it and paste into a plain-text editor: "difficulties" (p. 2), "sufficiently" (p. 20), "Božič" and "Skočaj" (references), the line of Eq. (5) with the union sign, and `η_head` (p. 16). Tell me exactly what pastes.
3. Upload that pdfLaTeX PDF to the checker and note whether the "Replaced characters" flag is still raised and its count.

## 6. Decisions needed before Steps 2 and 3

1. **Checker panel details for flag 2.** If the panel shows a count, a page, or the characters, send them. It decides between 3.2 (Greek tokens, about 70), 3.3 (ligature, 8) and 3.4 (operators, 26).
2. **Marker restyle (Step 2).** As you specified: dark text on a light red fill with a red outline, same size and position, in both `change_marker` and `change_marker_h`. This changes the look of the markers in Figs. 2 and 3 and of the legend in Figs. 8, 10, 11 and 17, and requires rebuilding six figure PDFs. No table or protected figure is touched.
3. **Legend entry "Cn Change Marker" in Figs. 8, 10, 11, 17.** These figures have no markers. Keep the entry (restyled), or remove it? Removing it changes visible content, so I will keep it unless you say otherwise.
4. **`ffi` ligature (Step 3).** There is no `cmap` equivalent for Tectonic. The options I see, none applied:
   - a. Leave the Tectonic PDF as it is and rely on a pdfLaTeX build with `cmap` + `glyphtounicode` for submission. No visible change.
   - b. Switch off only the `ffi` ligature under XeTeX, so the word is set as `ff` + `i`. The eight words change shape very slightly (the dot of the i is no longer merged with the f). Visible, so it needs your approval; I would show before/after crops first.
   - c. Correct the wrong ToUnicode entry in the finished PDF with a post-processing script. The page is unchanged and the text layer becomes correct, but it adds a step after every build.
5. **Greek math symbols.** My recommendation is to leave them. They are standard notation, and the flag is a prompt for a human reviewer, who will see ordinary math. If you want options for the look-alike cases (`η`, `ρ`, `γ`, `α`) I will prepare rendered samples in Step 3 before any change.
6. **Engine-guarded pdfLaTeX block (Step 3).** I can add `cmap`, `\input{glyphtounicode}` and `\pdfgentounicode=1` inside an `\ifPDFTeX` guard so they take effect in Overleaf and are ignored by Tectonic. I cannot test the pdfLaTeX branch here; you would have to confirm it in Overleaf.
