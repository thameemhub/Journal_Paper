# Flag 2 ("Replaced characters"): text-layer diagnosis (Step 1, report only), corrected version

**Correction, 2026-11-13.** This file replaces `MATH_FLAG_DIAGNOSIS.md`, which is kept unchanged. One thing differs: two tokens on page 19 (`λd`, `λt`) belong to the display equation Eq. (18) at `04_proposed_methodology.tex:256`. The first version listed them as inline text at line 259, three lines below. The class counts, the page counts and every other row are the same. Affected places: the "Where" table in 2.1, the `λ` row in section 5, and two rows of Appendix A. Raw output for this version is in `extract_v2/`.

**Later steps.** Sections 4 and 8 describe the state at the end of Step 1. The pdfLaTeX comparison has since been made; see `STEP2_FIX_REPORT.md`.

Date: 2026-11-13. No manuscript file was edited in this step. Repository state before the step: project `f7ace9b`, manuscript `118ad65`, both clean.

## Result in brief

1. **Your hypothesis is consistent with the text layer, but it cannot be confirmed**, because the checker's pages, count and characters are not available (the `[AUTHOR: ...]` field in the task was left unfilled, so I have recorded "not available").
2. The PDF contains **69 tokens in which a Greek letter and Latin letters sit in one word** (class a), for example `λd`, `ηhead`, `θbase`, `γconf`. Both extraction tools give the same 69. They are the only tokens in the 48 pages that mix two alphabets. Every one comes from a math-mode Greek command in the source. Nothing is disguised: the source files contain no non-ASCII bytes at all.
3. There is **no Greek outside math** (class e: 0), **no mathematical alphanumeric symbol** (class b: 0), no Cyrillic, no private-use code point and no zero-width or control character.
4. Two other things in the text layer are wrong and are not notation. They were in the 2026-11-11 diagnosis and are unchanged:
   - **Class d, 8 words:** the `ffi` ligature extracts as U+FB00 + `i` (`diﬀiculties`). All three tools agree.
   - **Class c, 26 glyphs in 22 tokens:** large operators and delimiters from the CMEX fonts have no Unicode mapping. What a reader gets depends on the tool: U+FFFD (PyMuPDF), an unrelated ASCII character such as `X`, `P`, `e`, `[` (pdfminer.six), or nothing (pdftotext).
5. The pdfLaTeX PDF is **not available** (no file at `layout_rounds\round4_integrity_flags_2026-11-11\overleaf_pdflatex.pdf`, and pdfLaTeX is not installed here), so the engine comparison in section 4 could not be made.

Which of classes a, c or d the checker counted is the one thing this report cannot tell you. Section 3 lists the page signatures that would settle it.

## Method

**PDF examined:** `manuscript/build_rewritten/main_ijprai_rewritten.pdf`, 48 pages, Tectonic 0.15.0 build of 2026-11-11 (MD5 `42b8c3f5…`, identical to `round4_integrity_flags_2026-11-11/main_ijprai_rewritten_AFTER_flag1_2026-11-11.pdf`). A copy is saved in this folder.

**Tools:**

| Tool | Version | Used for |
|---|---|---|
| PyMuPDF | 1.27.2.2 | characters with font and size, grouped into lines; ligatures kept as extracted |
| pdfminer.six | 20251107 | its own layout analysis (`LAParams`, `all_texts=True` so that text inside the figure PDFs is read) |
| pdftotext (xpdf) | 4.00 | third reading of the text only; it gives no fonts or positions, so it cannot detect classes c and e |

Counts: 98,567 non-space characters and 17,534 tokens (PyMuPDF); 98,275 and 17,642 (pdfminer.six); 98,326 and 17,383 (pdftotext).

**Token:** a run of characters with no whitespace, as each tool returns it. A token is listed if it contains a Greek letter, a mathematical alphanumeric symbol, U+FFFD, a private-use code point, an unmapped glyph, a presentation-form ligature, a CMEX glyph that extracts as ASCII, or a Latin letter joined to a letter-like symbol or accent character.

**Source location:** I rebuilt the paper once with SyncTeX into a scratch folder (no project file was written; the text layer of that build is identical to the examined PDF on all 48 pages) and looked up each token's position. Equation numbers are read from the page. Where SyncTeX reported the neighbouring line, the table says so. For text inside an included figure PDF, the location is the `\includegraphics` line and the figure's own `.tex` source.

Scripts: `layout_tools/mathflag_diagnose.py`, `mathflag_source_scan.py`, `mathflag_tables.py`. Raw output: `extract/` in this folder (`tokens_*.tsv` and `.json`, `summary.json`, `fonts.tsv`, `source_scan.json`).

## 1. Tokens found

Every token is listed in Appendix A (PyMuPDF, 142 rows) with page, token, code points, font and source location. Appendix B lists the tokens that pdfminer.six returns differently, Appendix C the same for pdftotext.

### 1.1 Counts by class

{{class_counts.md}}

"Greek only" is not one of your six classes. It is a Greek letter standing alone or next to a bracket or operator (`σ`, `(τ`, `γ∗`, `←θ`), with no Latin letter in the token, so it is not a mixed-alphabet token. I list it so that the Greek inventory in section 5 is complete. It includes the two `µ` (see 2.6).

pdftotext differs from the other two in class a (73 against 69) because it interleaves the subscript and the superscript of `γ*conf` into one token, `γc∗onf`, where the other tools return `γ∗` and `conf` separately (5 places), and because it splits one algorithm line differently.

### 1.2 Counts by page

{{per_page.md}}

Class b and class e are zero on every page.

## 2. Classification

### 2.1 Class a: Greek letter with Latin letters in one token (69)

All 69 come from Computer Modern math fonts (`CMMI` for the Greek letter, `CMR` or `CMMI` for the subscript). The text layer has no space between a symbol and its subscript, so the two extract as one word. This is how any LaTeX PDF behaves.

| Sub-type | Tokens | Examples |
|---|---|---|
| Greek base with a Latin subscript or superscript | 61 | `λd`, `λt`, `ηhead`, `ηbody`, `ηbase`, `θbase`, `γconf`, `ρbase`, `αc`, `βEMA` |
| Greek letter as the subscript of a Latin letter | 3 | `fθ`, `fθ∗`, `∇θLtotal` |
| Greek and Latin in one token but separated by a bracket | 3 | `M(θ)`, `Mstudent(θ∗)` (twice) |
| Both of the first two in one token | 2 | `−ηbase∇θLFasterRCNN`, `−η∇θLtotal` (Algorithm 1) |

| Where | Tokens |
|---|---|
| Inline math in running text | 44 |
| Algorithm 1 | 7 |
| Inside figure graphics (Fig. 6b: 2, Fig. 8: 3, Fig. 10: 1) | 6 |
| Display equations (Eq. 9, 18, 21, 22) | 7 |
| Figure captions (Fig. 2, Fig. 8) | 4 |
| Table cell (Table 11) | 1 |

Distinct forms, after removing surrounding punctuation: `λd` 21, `λt` 16, `θbase` 5, `ηbody` 4, `ηhead` 4, `γconf` 3, `αc` 2, `Mstudent(θ∗` 2, and one each of `fθ`, `fθ∗`, `ρbase`, `≥γconf`, `∇θLtotal`, `M(θ`, `−ηbase∇θLFasterRCNN`, `−η∇θLtotal`, `ηbase`, `βEMA`, `0.1×ηhead`, `λd=10`.

Two forms account for 37 of the 69: `λd` and `λt`.

### 2.2 Class b: mathematical alphanumeric symbols (0)

None. Bold and calligraphic math letters (`\mathbf{F}`, `\mathcal{L}`) extract as plain Latin letters from `CMBX` and `CMSY`.

### 2.3 Class c: unmapped operators and delimiters (26 glyphs)

All 26 are in `CMEX10` or `CMEX9`. Of the four embedded CMEX subsets, three have no ToUnicode map, and those three hold every one of these glyphs:

{{fonts_no_tounicode.md}}

All other 129 embedded font subsets (CMR, CMMI, CMSY, CMBX, MSBM, Latin Modern) have a ToUnicode map.

{{cmex.md}}

The glyph names in column 2 are the standard `cmex` encoding for the character code that pdfminer.six reports. I matched them against the source of each equation. I did not read the names from the font program.

Two consequences:

- The count depends on the tool: PyMuPDF gives 26 U+FFFD in 22 tokens, pdfminer.six gives 26 glyphs in 26 tokens (6 as `(cid:N)`, 20 as ASCII), pdftotext gives nothing.
- In pdfminer.six five `\widetilde` accents become the letter `e` joined to the next letter (`eX`, `eCi`), and nine `\sum` signs become `X` or `P`. To a checker these would be Latin letters that do not belong to the word, with no foreign alphabet involved.

### 2.4 Class d: ligature mismapping (8 words)

| Page | Token | Source |
|---|---|---|
| 2 | `diﬀiculties:` | `01_introduction.tex:8` |
| 12 | `insuﬀicient` | `04_proposed_methodology.tex:64` |
| 20 | `suﬀiciently` | `04_proposed_methodology.tex:259` |
| 20 | `eﬀicient` (second half of "coefficient", hyphenated at a line end) | `04_proposed_methodology.tex:259` |
| 26 | `oﬀicial` | `05_dataset_experimental_design.tex:117` (note under Table 4) |
| 28 | `eﬀiciency` | `06_implementation_details.tex:34` |
| 48 | `(aﬀili-` (twice, "affiliated") | `main_ijprai_rewritten.tex:175` and `:176` (biographies) |

Each is U+FB00 (LATIN SMALL LIGATURE FF) followed by `i`, where the page shows the `ffi` ligature. The other ligatures (`ff`, `fi`, `fl`, `ffl`) extract as plain letters. U+FB00 is a Latin character, so this is a presentation form inside a Latin word, not a second alphabet. All three tools agree on all 8.

### 2.5 Class e: Greek outside math (0)

None. Every Greek character in the PDF is set in `CMMI5` to `CMMI10`. No Greek character is in a text font (Latin Modern). The sources contain no text-mode Greek command (`\textmu`, `\textalpha`, `upgreek` and similar: 0 matches) and 0 non-ASCII bytes in 34 files (main file, 13 sections, 4 style files, 16 figure sources).

Greek letters do appear inside captions, table cells and notes, but always in math mode. Those are counted under class a or "Greek only", with the location in Appendix A: Fig. 2, 8, 10 and 17 captions; Table 9 (cells `(µ)` and `(σ)`, and the note); Table 11 (cell `(λd=10)`); the Table 12 note.

### 2.6 Class f: other (16 tokens in PyMuPDF, 17 in pdfminer.six)

| What | Tokens | Detail |
|---|---|---|
| Math accent extracted as a separate spacing character next to a Latin letter | 15 (16 in pdfminer.six, which splits one token in two) | `\hat` gives U+02C6 before the letter: `ˆvi`, `ˆci`, `Dcos(ˆva,`. `\tilde` gives U+02DC: `IoU(˜bi,˜bj)`. Pages 8, 12, 14, 18, 21. pdftotext puts the accent after the letter (`vˆi`). |
| Letter-like symbol joined to a Latin word | 1 | `ℓ2-norms` (U+2113 from `\ell`), page 17, `04_proposed_methodology.tex:203` |

Not in any class, noted for completeness:

- `\mu` extracts as U+00B5 MICRO SIGN, not U+03BC GREEK SMALL LETTER MU (2 places: page 25 and Table 9 on page 32). It stands alone in brackets, so no token mixes it with Latin letters.
- By the Unicode Script property, U+00B5, U+2113, U+02C6 and U+02DC are "Common", not Greek, and U+FB00 is Latin. A test that only compares the scripts of the letters inside a word would therefore fire on class a and on nothing else in this PDF. Whether the checker works that way is not known.
- The accented names in the references (á, č, Š, ž) are correctly encoded Latin letters.
- Appendix D gives the full non-ASCII inventory. The three tools agree on every code point except U+FFFD.

## 3. Comparison with the checker's pages and counts

**The match cannot be confirmed.** No pages, count or characters were supplied.

If the expanded card shows any of these, the cause can be decided from this table:

| If the checker shows | Then it points to |
|---|---|
| Pages 2, 26 or 48 | class d (ligature). Those pages contain nothing else. |
| Page 13 | class c (unmapped glyphs in Fig. 4). That page contains nothing else. |
| Pages 3, 9, 10, 11, 16, 34, 35 or 36 | class a (Greek with Latin). Those pages contain nothing else. |
| Page 14 only | class f (accent characters) |
| A count near 69, or 37 on `λ` | class a |
| A count of 8 | class d |
| A count of 22 to 26, concentrated on page 17 | class c |
| Highlighted characters `λ η θ γ α β ρ` | class a |
| Highlighted `ff`, or words like "difficulties", "sufficiently" | class d |
| Highlighted `X`, `P`, `e` or a blank next to an equation | class c |

The card title, "Letters are swapped with similar characters from another alphabet", describes class a most closely, since only class a involves a second alphabet. That is a reading of the title, not evidence about the checker.

## 4. Tectonic and pdfLaTeX text layers

**Not available.** There is no pdfLaTeX PDF in the round 4 folder or elsewhere in the project, and pdfLaTeX is not installed on this machine. No class-by-class comparison could be made.

To make it possible: follow `round4_integrity_flags_2026-11-11/OVERLEAF_TEST.md`, download the PDF from Overleaf (compiler set to pdfLaTeX) and save it as `layout_rounds\round4_integrity_flags_2026-11-11\overleaf_pdflatex.pdf`. Then the same script gives the same tables for that file:

`python layout_tools\mathflag_diagnose.py <that pdf> - manuscript\build_rewritten\main_ijprai_rewritten.aux <out folder> pdflatex`

What I expect, stated as expectation and not measured:

| Class | Expectation under pdfLaTeX with the `\ifPDFTeX` block (cmap, glyphtounicode, `\pdfgentounicode=1`) |
|---|---|
| a | Remains. The Greek letters are real Greek code points in either engine, and a subscript is never separated by a space. |
| c | Should be reduced or removed for the body text, because `glyphtounicode` assigns Unicode values to glyph names. Whether it covers every CMEX glyph listed in 2.3 is untested. |
| c, inside figures | Remains unless the figure PDFs are also rebuilt with pdfLaTeX: the three `\widetilde` glyphs on page 13 are inside Fig. 4a and 4b, which were compiled separately with Tectonic and are embedded as they are. |
| d | Should be removed in the body text. Untested. |
| a, inside figures | Remains (6 tokens in Figs. 6b, 8, 10). |

This is the reason Step 2 item 1 needs your Overleaf PDF before I can report before and after counts.

## 5. Greek symbols used in the paper

Nothing in this table was changed. Counts are characters in the text layer. The three tools agree on every count and code point.

{{greek.md}}

Total: 98 characters (96 in the Greek block, 2 as U+00B5).

Source constructs behind these, with file and line, are in Appendix E.

How they extract, in short: each Greek letter comes out as the correct Unicode Greek letter, except `\mu`, which comes out as the micro sign. A following subscript is joined to it with no space. Where a symbol has both a subscript and a superscript (`\gamma_{\mathrm{conf}}^*`, 4 places, and once inside the Fig. 17 graphic), PyMuPDF and pdfminer.six return `γ∗` and `conf` as two tokens, and pdftotext returns `γc∗onf`.

## 6. Observations for the later steps (nothing changed)

These came up while tracing the tokens. They are listed for your decision in Steps 2 and 3.

1. **Subscript and superscript forms are already consistent.** Word labels use `\mathrm{...}` in all 183 places (`_{\mathrm{head}}`, `_{\mathrm{base}}`, `_{\mathrm{conf}}`, `_{\mathrm{EMA}}` and so on). There is no `\text{...}`, `\textrm{...}` or bare italic word used as a label. The 23 bare two-letter subscripts are index pairs (`D_{an}`, `D_{ap}`, `S_{an}`, `S_{ap}`, `S_{ij}`: anchor, positive, negative, and indices i, j), for which italic is the standard form. I see nothing for Step 2 item 2 to change.
2. **The operating threshold is written three ways.** `\gamma_{\mathrm{conf}}^*` in the text (3 places) and in the Table 12 note, `\gamma^*` in the captions of Fig. 10 and Fig. 17 (`04_proposed_methodology.tex:321`, `10_deployment_considerations.tex:45`), and `\gamma^*_{\mathrm{conf}}` inside the Fig. 17 graphic (`fig6_deployment_pipeline.tex:46`; this prints the same as the first form). Making the two captions match the text would change visible content, so it needs your approval.
3. **Two letters carry two meanings each.** `σ` is the Gaussian-noise level in sample synthesis (pages 12, 28) and the sample standard deviation over seeds (pages 25, 32). `β` is the salt-and-pepper fraction (pages 12, 28) and, as `β_EMA`, the EMA decay (page 27).
4. **Algorithm 1 uses a plain `η`** in the Stage 2 update (`04_proposed_methodology.tex:304`), where the text uses `η_head` and `η_body`.
5. **Unused macros.** `notation.tex` defines `\lambdad`, `\lambdat`, `\thetabase`, `\thetat` and `\gammaconf`, but the sections write the symbols out directly. No effect on the PDF.
6. **Protected region.** Five listed tokens are inside Tables 6 to 13: `(µ)`, `(σ)` and `σ` in Table 9 and its note, `(λd=10)` in Table 11, `γ∗` in the Table 12 note. None is in Figs. 12 to 16. They are listed only.
7. **Figure graphics.** 11 listed tokens sit inside separately compiled figure PDFs (Fig. 4a, 4b, 6b, 7b, 8, 10, 17). Any change to how they extract would mean rebuilding those figures, as in the Flag 1 fix.

## 7. Limits of this diagnosis

- I do not know how the checker extracts text or what it counts. Three extractors already disagree on class c, so its counts need not equal any column here.
- Token boundaries differ slightly between tools (Appendices B and C). Class a is 69 in two tools and 73 in the third.
- The source line comes from SyncTeX and is exact for most tokens. For 12 tokens SyncTeX reported the adjacent line and the script took the nearest line that contains the command. Those rows are marked.
- The CMEX glyph names are from the standard encoding table, as noted in 2.3.

## 8. What I need from you before Step 2

1. **The checker's expanded card for Flag 2**, if it can be opened: pages, count, and the characters or words it highlights. Section 3 shows how each answer decides the cause.
2. **The Overleaf pdfLaTeX PDF**, saved at the path in section 4. Without it, Step 2 items 1 and 4 (confirming the `\ifPDFTeX` block and the final text layer in the pdfLaTeX build) cannot be verified here.
3. **Approval to start Step 2.** With what is known now, Step 2 would change no source line for items 2 and 3 (observation 1 above, and class e is empty). The only pending work would be the pdfLaTeX verification, which depends on item 2.

---

## Appendix A. All listed tokens, PyMuPDF (142)

Class labels: (a) Greek with Latin, (c) unmapped operator or delimiter, (d) ligature, (f) other, "Greek only" = Greek letter with no Latin letter in the token. Fonts are given as name@size in points. File names are relative to `manuscript/sections_rewritten/` unless they start with `main_`.

{{tokens_pymupdf.md}}

## Appendix B. Tokens that pdfminer.six returns differently (40)

The other 107 listed pdfminer.six tokens are identical to rows in Appendix A. The differences are the CMEX glyphs (ASCII or `(cid:N)` where PyMuPDF gives U+FFFD) and a few token boundaries.

{{tokens_pdfminer_diff.md}}

## Appendix C. Tokens that pdftotext returns differently (32)

pdftotext gives no font or position, so these rows have no source column. The unmapped CMEX glyphs are absent from its output.

{{tokens_pdftotext_diff.md}}

## Appendix D. Non-ASCII characters in the text layer, by tool

{{nonascii.md}}

## Appendix E. Greek constructs in the source

`notation.tex` definitions are left out. File names are relative to `manuscript/sections_rewritten/` or `manuscript/figures/src/`.

{{greek_source.md}}
