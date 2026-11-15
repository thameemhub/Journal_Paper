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

| Class | What it is | PyMuPDF | pdfminer.six | pdftotext | Pages (PyMuPDF) |
|---|---|---|---|---|---|
| (a) | Greek letter + Latin letter in one token | 69 | 69 | 73 | 3 (x4), 6, 7 (x3), 8, 9 (x2), 10 (x2), 11 (x2), 12, 16 (x4), 17, 19 (x11), 20 (x5), 21 (x8), 22 (x4), 27 (x2), 28 (x7), 34 (x8), 35, 36, 43 |
| Greek only | Greek letter, no Latin letter in the token (not mixed) | 27 | 27 | 23 | 6, 7 (x3), 12 (x2), 21 (x5), 22 (x2), 25 (x2), 28 (x3), 32 (x5), 37, 42 (x3) |
| (b) | Math alphanumeric symbol U+1D400-1D7FF | 0 | 0 | 0 | none |
| (c) | Unmapped operator or delimiter | 22 | 26 | 0 (no font data; see text) | 6, 7 (x2), 8, 12, 13 (x3), 17 (x8), 18, 19, 27 (x3), 43 |
| (d) | Ligature mismapping | 8 | 8 | 8 | 2, 12, 20 (x2), 26, 28, 48 (x2) |
| (e) | Greek outside math | 0 | 0 | 0 (no font data; see text) | none |
| (f) | Other | 16 | 17 | 16 | 8 (x2), 12, 14, 17, 18 (x8), 21 (x3) |

"Greek only" is not one of your six classes. It is a Greek letter standing alone or next to a bracket or operator (`σ`, `(τ`, `γ∗`, `←θ`), with no Latin letter in the token, so it is not a mixed-alphabet token. I list it so that the Greek inventory in section 5 is complete. It includes the two `µ` (see 2.6).

pdftotext differs from the other two in class a (73 against 69) because it interleaves the subscript and the superscript of `γ*conf` into one token, `γc∗onf`, where the other tools return `γ∗` and `conf` separately (5 places), and because it splits one algorithm line differently.

### 1.2 Counts by page

| Page | (a) | Greek only | (c) PyMuPDF / pdfminer | (d) | (f) PyMuPDF / pdfminer |
|---|---|---|---|---|---|
| 2 |  |  |  | 1 |  |
| 3 | 4 |  |  |  |  |
| 6 | 1 | 1 | 1 / 1 |  |  |
| 7 | 3 | 3 | 2 / 2 |  |  |
| 8 | 1 |  | 1 / 1 |  | 2 / 2 |
| 9 | 2 |  |  |  |  |
| 10 | 2 |  |  |  |  |
| 11 | 2 |  |  |  |  |
| 12 | 1 | 2 | 1 / 1 | 1 | 1 / 2 |
| 13 |  |  | 3 / 3 |  |  |
| 14 |  |  |  |  | 1 / 1 |
| 16 | 4 |  |  |  |  |
| 17 | 1 |  | 8 / 12 |  | 1 / 1 |
| 18 |  |  | 1 / 1 |  | 8 / 8 |
| 19 | 11 |  | 1 / 1 |  |  |
| 20 | 5 |  |  | 2 |  |
| 21 | 8 | 5 |  |  | 3 / 3 |
| 22 | 4 | 2 |  |  |  |
| 25 |  | 2 |  |  |  |
| 26 |  |  |  | 1 |  |
| 27 | 2 |  | 3 / 3 |  |  |
| 28 | 7 | 3 |  | 1 |  |
| 32 |  | 5 |  |  |  |
| 34 | 8 |  |  |  |  |
| 35 | 1 |  |  |  |  |
| 36 | 1 |  |  |  |  |
| 37 |  | 1 |  |  |  |
| 42 |  | 3 |  |  |  |
| 43 | 1 |  | 1 / 1 |  |  |
| 48 |  |  |  | 2 |  |
| **Total** | 69 | 27 | 22 / 26 | 8 | 16 / 17 |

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

| Font (subset) | Type | ToUnicode map | Pages |
|---|---|---|---|
| BKINPV+CMEX10 | Type1 | none | 6,7,8,12,17,18,19,27,43 |
| TQTHRL+CMEX9 | Type1 | none | 13 |
| IXFAWU+CMEX9 | Type1 | none | 13 |

All other 129 embedded font subsets (CMR, CMMI, CMSY, CMBX, MSBM, Latin Modern) have a ToUnicode map.

| CMEX10/CMEX9 slot | Glyph (standard cmex encoding) | LaTeX construct | Count | Pages | Where | PyMuPDF | pdfminer.six | pdftotext |
|---|---|---|---|---|---|---|---|---|
| 0x0D | vextenddouble | `\left\\| ... \right\\| extension piece` | 6 | 17 (x6) | Eq. (15) | U+FFFD | `(cid:13)` | dropped |
| 0x58 | summationdisplay | `\sum (display)` | 5 | 7 (x2), 17 (x2), 18 | Eq. (15); Eq. (17); Eq. (6); Eq. (7) | U+FFFD | `X` | dropped |
| 0x65 | tildewide | `\widetilde` | 5 | 12, 13 (x3), 43 | Fig. 4a graphic; Fig. 4b graphic; paragraph, Sec. "Instance-Level Sample Synthesis"; paragraph, Sec. "Limitations and Future Work" | U+FFFD | `e` | dropped |
| 0x50 | summationtext | `\sum (text size)` | 4 | 8, 17 (x2), 19 | Eq. (15); Eq. (16); Eq. (9); paragraph, Sec. "Unified Multi-Task Training Objective" | U+FFFD | `P` | dropped |
| 0x5B | uniondisplay | `\bigcup (display)` | 1 | 6 | Eq. (5) | U+FFFD | `[` | dropped |
| 0x22 | bracketleftBigg | `\left[ (tall)` | 1 | 17 | Eq. (15) | U+FFFD | `"` | dropped |
| 0x23 | bracketrightBigg | `\right] (tall)` | 1 | 17 | Eq. (15) | U+FFFD | `#` | dropped |
| 0x12 | parenleftbigg | `\left( (tall)` | 1 | 27 | Eq. (20) | U+FFFD | `(cid:18)` | dropped |
| 0x72 | radicalbigg | `\sqrt (tall)` | 1 | 27 | Eq. (20) | U+FFFD | `r` | dropped |
| 0x13 | parenrightbigg | `\right) (tall)` | 1 | 27 | Eq. (20) | U+FFFD | `(cid:19)` | dropped |
| | | **Total** | **26** | | | | | |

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

| Symbol | LaTeX | Meaning in the paper | Count | Pages | Where (equation, figure, table, algorithm, or inline) | Extracts as (all three tools) | Token forms in the text layer (PyMuPDF) |
|---|---|---|---|---|---|---|---|
| α | `\alpha` | Per-channel gain factor of the photometric perturbation in sample synthesis (`\alpha_c`, drawn from U(0.8, 1.2)). | 2 | 12, 28 | inline (x2) | U+03B1 GREEK SMALL LETTER ALPHA | `αc` x2 |
| β | `\beta` | Two uses: salt-and-pepper noise fraction in sample synthesis (`\beta`, range 0.0-0.02); EMA decay rate (`\beta_{\mathrm{EMA}}` = 0.999). | 3 | 12, 27, 28 | inline (x3) | U+03B2 GREEK SMALL LETTER BETA | `β` x2, `βEMA` |
| γ | `\gamma` | Confidence threshold: `\gamma_{\mathrm{conf}}` (candidate threshold) and `\gamma_{\mathrm{conf}}^*` / `\gamma^*` (selected operating threshold, 0.60). | 11 | 7, 8, 22 (x2), 28 (x2), 36, 37, 42 (x3) | Eq. (9); Fig. 10 caption; Fig. 17 caption; Fig. 17 graphic; Table 12 note; inline (x6) | U+03B3 GREEK SMALL LETTER GAMMA | `γ∗` x5, `γconf` x3, `γ∗=` x2, `≥γconf` |
| η | `\eta` | Learning rate: `\eta_{\mathrm{base}}` (0.005, base training), `\eta_{\mathrm{head}}` (0.001), `\eta_{\mathrm{body}}` (0.0001), plain `\eta` in Algorithm 1. | 12 | 16 (x2), 20 (x2), 21 (x2), 27, 28 (x3), 34 (x2) | Algorithm 1 line (x2); Eq. (21) (x2); inline (x8) | U+03B7 GREEK SMALL LETTER ETA | `ηbody` x4, `ηhead` x4, `−ηbase∇θLFasterRCNN`, `−η∇θLtotal`, `ηbase`, `0.1×ηhead` |
| θ | `\theta` | Detector weights: `\theta`, adapted weights `\theta^*`, frozen teacher weights `\theta_{\mathrm{base}}`; also the index of the gradient `\nabla_\theta`. | 19 | 6 (x2), 7, 19, 20, 21 (x12), 22 (x2) | Algorithm 1 line (x12); Fig. 10 graphic; Fig. 8 graphic; inline (x5) | U+03B8 GREEK SMALL LETTER THETA | `θbase` x5, `θ` x3, `←θ` x3, `Mstudent(θ∗` x2, `fθ`, `fθ∗`, `∇θLtotal`, `M(θ`, `−ηbase∇θLFasterRCNN`, `−η∇θLtotal` |
| λ | `\lambda` | Loss weights: `\lambda_d` (hint-distillation weight, 10.0) and `\lambda_t` (triplet weight, 0.5). | 38 | 3 (x4), 9 (x2), 10 (x2), 11 (x2), 16 (x2), 17, 19 (x10), 20 (x2), 21, 22 (x2), 28 (x2), 34 (x6), 35, 43 | Eq. (18) (x2); Eq. (22) (x2); Fig. 2 caption (x2); Fig. 6b graphic (x2); Fig. 8 caption (x2); Fig. 8 graphic (x2); Table 11 cell; inline (x25) | U+03BB GREEK SMALL LETTER LAMDA | `λd` x21, `λt` x16, `λd=10` |
| µ | `\mu` | Empirical mean over the three support seeds (`\mu`). | 2 | 25, 32 | Table 9 cell; inline | U+00B5 MICRO SIGN | `µ` x2 |
| ρ | `\rho` | Base-class retention ratio (`\rho_{\mathrm{base}}`). | 1 | 7 | inline | U+03C1 GREEK SMALL LETTER RHO | `ρbase` |
| σ | `\sigma` | Two uses: Gaussian-noise standard deviation in sample synthesis; sample standard deviation over seeds. | 7 | 12, 25, 28, 32 (x4) | Table 9 cell; Table 9 note; inline (x5) | U+03C3 GREEK SMALL LETTER SIGMA | `σ` x6, `σ/` |
| τ | `\tau` | IoU matching threshold (`\tau` = 0.50, 0.75, range 0.50-0.95). | 3 | 7 (x3) | inline (x3) | U+03C4 GREEK SMALL LETTER TAU | `τ` x3 |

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

| # | Page | Token | Code points | Font @ size (pt) | Class | Source file:line | Location |
|---|---|---|---|---|---|---|---|
| 1 | 2 | `diﬀiculties:` | U+0064 U+0069 U+FB00 U+0069 U+0063 U+0075 U+006C U+0074 U+0069 U+0065 U+0073 U+003A | LMRoman10-Regular@10.0 | (d) | 01_introduction.tex:8 | paragraph, Sec. "Introduction" |
| 2 | 3 | `λd,` | U+03BB U+0064 U+002C | CMMI10@10.0, CMMI7@7.0, LMRoman10-Regular@10.0 | (a): Greek base + Latin subscript/superscript | 01_introduction.tex:20 | inline math, list item, Sec. "Introduction" |
| 3 | 3 | `λt,` | U+03BB U+0074 U+002C | CMMI10@10.0, CMMI7@7.0, LMRoman10-Regular@10.0 | (a): Greek base + Latin subscript/superscript | 01_introduction.tex:20 | inline math, list item, Sec. "Introduction" |
| 4 | 3 | `(λd` | U+0028 U+03BB U+0064 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 01_introduction.tex:20 | inline math, list item, Sec. "Introduction" |
| 5 | 3 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 01_introduction.tex:20 | inline math, list item, Sec. "Introduction" |
| 6 | 6 | `fθ` | U+0066 U+03B8 | CMMI10@10.0, CMMI7@7.0 | (a): Greek as subscript/superscript of Latin | 03_problem_formulation.tex:29 | inline math, list item, Sec. "Two-Stage Training Protocol" |
| 7 | 6 | `θ` | U+03B8 | CMMI10@10.0 | Greek only | 03_problem_formulation.tex:29 | inline math, list item, Sec. "Two-Stage Training Protocol" |
| 8 | 6 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 03_problem_formulation.tex:31 | Eq. (5) (display); large operators in this source: `\bigcup` [source lines 31-33] |
| 9 | 7 | `fθ∗.` | U+0066 U+03B8 U+2217 U+002E | CMMI10@10.0, CMMI7@7.0, CMSY5@5.0, LMRoman10-Regular@10.0 | (a): Greek as subscript/superscript of Latin | 03_problem_formulation.tex:34 | inline math, list item, Sec. "Two-Stage Training Protocol" |
| 10 | 7 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 03_problem_formulation.tex:45 | Eq. (6) (display); large operators in this source: `\frac` `\sum` [source lines 45-47] |
| 11 | 7 | `τ` | U+03C4 | CMMI10@10.0 | Greek only | 03_problem_formulation.tex:48 | inline math, list item, Sec. "Evaluation Criteria and Line-Screening Metrics" |
| 12 | 7 | `(τ` | U+0028 U+03C4 | LMRoman10-Regular@10.0, CMMI10@10.0 | Greek only | 03_problem_formulation.tex:48 | inline math, list item, Sec. "Evaluation Criteria and Line-Screening Metrics" |
| 13 | 7 | `τ` | U+03C4 | CMMI10@10.0 | Greek only | 03_problem_formulation.tex:48 | inline math, list item, Sec. "Evaluation Criteria and Line-Screening Metrics" [SyncTeX line 49; construct on nearest line 48] |
| 14 | 7 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 03_problem_formulation.tex:50 | Eq. (7) (display); large operators in this source: `\frac` `\sum` [source lines 50-52] |
| 15 | 7 | `ρbase` | U+03C1 U+0062 U+0061 U+0073 U+0065 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 03_problem_formulation.tex:53 | inline math, list item, Sec. "Evaluation Criteria and Line-Screening Metrics" |
| 16 | 7 | `γconf` | U+03B3 U+0063 U+006F U+006E U+0066 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 03_problem_formulation.tex:58 | inline math, list item, Sec. "Evaluation Criteria and Line-Screening Metrics" |
| 17 | 8 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 03_problem_formulation.tex:60 | Eq. (9) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 60-62] |
| 18 | 8 | `[∃ˆci` | U+005B U+2203 U+02C6 U+0063 U+0069 | CMR10@10.0, CMSY10@10.0, CMMI10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 03_problem_formulation.tex:60 | Eq. (9) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 60-62] |
| 19 | 8 | `score(ˆci)` | U+0073 U+0063 U+006F U+0072 U+0065 U+0028 U+02C6 U+0063 U+0069 U+0029 | CMR10@10.0, CMMI10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 03_problem_formulation.tex:60 | Eq. (9) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 60-62] |
| 20 | 8 | `≥γconf]` | U+2265 U+03B3 U+0063 U+006F U+006E U+0066 U+005D | CMSY10@10.0, CMMI10@10.0, CMR7@7.0, CMR10@10.0 | (a): Greek base + Latin subscript/superscript | 03_problem_formulation.tex:61 | Eq. (9) (display) [SyncTeX line 62; construct on nearest line 61] |
| 21 | 9 | `λd` | U+03BB U+0064 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:36 | inline math, paragraph, Sec. "Proposed Architecture: Extreme R-CNN for Container Defect Detection" |
| 22 | 9 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:36 | inline math, paragraph, Sec. "Proposed Architecture: Extreme R-CNN for Container Defect Detection" |
| 23 | 10 | `(λd` | U+0028 U+03BB U+0064 | LMRoman8-Regular@8.0, CMMI8@8.0, CMMI6@6.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:32 | Fig. 2 caption |
| 24 | 10 | `(λt` | U+0028 U+03BB U+0074 | LMRoman8-Regular@8.0, CMMI8@8.0, CMMI6@6.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:32 | Fig. 2 caption |
| 25 | 11 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:58 | inline math, list item, Sec. "Architectural Alignment and Change Mapping" |
| 26 | 11 | `(λd` | U+0028 U+03BB U+0064 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:59 | inline math, list item, Sec. "Architectural Alignment and Change Mapping" |
| 27 | 12 | `insuﬀicient` | U+0069 U+006E U+0073 U+0075 U+FB00 U+0069 U+0063 U+0069 U+0065 U+006E U+0074 | LMRoman10-Regular@10.0 | (d) | 04_proposed_methodology.tex:64 | paragraph, Sec. "Architectural Alignment and Change Mapping" |
| 28 | 12 | `αc` | U+03B1 U+0063 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:86 | inline math, paragraph, Sec. "Instance-Level Sample Synthesis" |
| 29 | 12 | `σ` | U+03C3 | CMMI10@10.0 | Greek only | 04_proposed_methodology.tex:86 | inline math, paragraph, Sec. "Instance-Level Sample Synthesis" [SyncTeX line 87; construct on nearest line 86] |
| 30 | 12 | `β` | U+03B2 | CMMI10@10.0 | Greek only | 04_proposed_methodology.tex:86 | inline math, paragraph, Sec. "Instance-Level Sample Synthesis" |
| 31 | 12 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 04_proposed_methodology.tex:86 | paragraph, Sec. "Instance-Level Sample Synthesis"; large operators in this source: `\widetilde` |
| 32 | 12 | `IoU(˜bi,˜bj)` | U+0049 U+006F U+0055 U+0028 U+02DC U+0062 U+0069 U+002C U+02DC U+0062 U+006A U+0029 | CMR10@10.0, CMMI10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:87 | Eq. (11) (display) [source lines 87-89] |
| 33 | 13 | `�Ci` | U+FFFD U+0043 U+0069 | CMEX9@7.0, CMMI9@7.1, CMMI6@4.7 | (c): U+FFFD | 04_proposed_methodology.tex:73 | Fig. 4a graphic (text inside the included figure PDF) [figure source fig_supp4a_synth_perturb.tex] |
| 34 | 13 | `�` | U+FFFD | CMEX9@7.0 | (c): U+FFFD | 04_proposed_methodology.tex:78 | Fig. 4b graphic (text inside the included figure PDF) [figure source fig_supp4b_synth_canvas.tex] |
| 35 | 13 | `�` | U+FFFD | CMEX9@7.0 | (c): U+FFFD | 04_proposed_methodology.tex:78 | Fig. 4b graphic (text inside the included figure PDF) [figure source fig_supp4b_synth_canvas.tex] |
| 36 | 14 | `(ˆvi` | U+0028 U+02C6 U+0076 U+0069 | LMRoman10-Regular@10.0, CMR10@10.0, CMBX10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:122 | paragraph, Sec. "Classification Branch (FC Head)" |
| 37 | 16 | `λd` | U+03BB U+0064 | CMMI9@7.1, CMMI6@4.7 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:182 | Fig. 6b graphic (text inside the included figure PDF) [figure source fig_supp2b_hint_loss.tex L31,38] |
| 38 | 16 | `λd` | U+03BB U+0064 | CMMI9@7.1, CMMI6@4.7 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:182 | Fig. 6b graphic (text inside the included figure PDF) [figure source fig_supp2b_hint_loss.tex L31,38] |
| 39 | 16 | `(ηbody` | U+0028 U+03B7 U+0062 U+006F U+0064 U+0079 | LMRoman10-Regular@10.0, CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:166 | inline math, paragraph, Sec. "Gradient Propagation and Architectural Attribution" |
| 40 | 16 | `ηhead).` | U+03B7 U+0068 U+0065 U+0061 U+0064 U+0029 U+002E | CMMI10@10.0, CMR7@7.0, LMRoman10-Regular@10.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:166 | inline math, paragraph, Sec. "Gradient Propagation and Architectural Attribution" |
| 41 | 17 | `�B` | U+FFFD U+0042 | CMEX10@10.0, CMMI7@7.0 | (c): U+FFFD | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 42 | 17 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 43 | 17 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 44 | 17 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 45 | 17 | `���FS,b` | U+FFFD U+FFFD U+FFFD U+0046 U+0053 U+002C U+0062 | CMEX10@10.0, CMBX10@10.0, CMMI7@7.0 | (c): U+FFFD | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 46 | 17 | `���` | U+FFFD U+FFFD U+FFFD | CMEX10@10.0 | (c): U+FFFD | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 47 | 17 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 48 | 17 | `λd` | U+03BB U+0064 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:199 | inline math, paragraph, Sec. "Feature-Level Hint Distillation" |
| 49 | 17 | `ℓ2-norms` | U+2113 U+0032 U+002D U+006E U+006F U+0072 U+006D U+0073 | CMMI10@10.0, CMR7@7.0, LMRoman10-Regular@10.0 | (f): letter-like symbol + Latin | 04_proposed_methodology.tex:203 | paragraph, Sec. "Cosine Normalized Classifier and Metric Triplet Learning" |
| 50 | 17 | `�\|C\|` | U+FFFD U+007C U+0043 U+007C | CMEX10@10.0, CMSY7@7.0 | (c): U+FFFD | 04_proposed_methodology.tex:225 | Eq. (16) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 225-228] |
| 51 | 18 | `∥ˆv∥2` | U+2225 U+02C6 U+0076 U+2225 U+0032 | CMSY9@7.1, CMR9@7.1, CMBX9@7.1, CMR6@4.7 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:213 | Fig. 7b graphic (text inside the included figure PDF) [figure source fig_supp3b_triplet_after.tex] |
| 52 | 18 | `ˆvi` | U+02C6 U+0076 U+0069 | CMR10@10.0, CMBX10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:232 | paragraph, Sec. "Siamese Cosine Triplet Metric Learning" |
| 53 | 18 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 04_proposed_methodology.tex:233 | Eq. (17) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 233-236] |
| 54 | 18 | `Dcos(ˆva,` | U+0044 U+0063 U+006F U+0073 U+0028 U+02C6 U+0076 U+0061 U+002C | CMSY10@10.0, CMR7@7.0, CMR10@10.0, CMBX10@10.0, CMMI7@7.0, CMMI10@10.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:233 | Eq. (17) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 233-236] |
| 55 | 18 | `ˆvp)` | U+02C6 U+0076 U+0070 U+0029 | CMR10@10.0, CMBX10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:233 | Eq. (17) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 233-236] |
| 56 | 18 | `−Dcos(ˆva,` | U+2212 U+0044 U+0063 U+006F U+0073 U+0028 U+02C6 U+0076 U+0061 U+002C | CMSY10@10.0, CMR7@7.0, CMR10@10.0, CMBX10@10.0, CMMI7@7.0, CMMI10@10.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:233 | Eq. (17) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 233-236] |
| 57 | 18 | `ˆvn)` | U+02C6 U+0076 U+006E U+0029 | CMR10@10.0, CMBX10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:233 | Eq. (17) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 233-236] |
| 58 | 18 | `ˆv⊤` | U+02C6 U+0076 U+22A4 | CMR10@10.0, CMBX10@10.0, CMSY7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:239 | paragraph, Sec. "Siamese Cosine Triplet Metric Learning" |
| 59 | 18 | `ˆvj` | U+02C6 U+0076 U+006A | CMR10@10.0, CMBX10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:239 | paragraph, Sec. "Siamese Cosine Triplet Metric Learning" |
| 60 | 19 | `λd` | U+03BB U+0064 | CMMI9@7.1, CMMI6@4.7 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:247 | Fig. 8 graphic (text inside the included figure PDF) [figure source fig3_loss_flow.tex L39,44] |
| 61 | 19 | `λt` | U+03BB U+0074 | CMMI9@7.1, CMMI6@4.7 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:247 | Fig. 8 graphic (text inside the included figure PDF) [figure source fig3_loss_flow.tex L39,44] |
| 62 | 19 | `∇θLtotal` | U+2207 U+03B8 U+004C U+0074 U+006F U+0074 U+0061 U+006C | CMSY9@7.1, CMMI6@4.7, CMR6@4.7 | (a): Greek as subscript/superscript of Latin | 04_proposed_methodology.tex:247 | Fig. 8 graphic (text inside the included figure PDF) [figure source fig3_loss_flow.tex L66] |
| 63 | 19 | `(λd` | U+0028 U+03BB U+0064 | LMRoman8-Regular@8.0, CMMI8@8.0, CMMI6@6.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:248 | Fig. 8 caption |
| 64 | 19 | `(λt` | U+0028 U+03BB U+0074 | LMRoman8-Regular@8.0, CMMI8@8.0, CMMI6@6.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:248 | Fig. 8 caption |
| 65 | 19 | `λd` | U+03BB U+0064 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:252 | inline math, paragraph, Sec. "Unified Multi-Task Training Objective" |
| 66 | 19 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:252 | inline math, paragraph, Sec. "Unified Multi-Task Training Objective" |
| 67 | 19 | `�Ltotal,` | U+FFFD U+004C U+0074 U+006F U+0074 U+0061 U+006C U+002C | CMEX10@10.0, CMSY10@10.0, CMR7@7.0, LMRoman10-Regular@10.0 | (c): U+FFFD | 04_proposed_methodology.tex:252 | paragraph, Sec. "Unified Multi-Task Training Objective"; large operators in this source: `\sum` |
| 68 | 19 | `λd` | U+03BB U+0064 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:256 | Eq. (18) (display) [SyncTeX line 258; construct on nearest line 256] |
| 69 | 19 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:256 | Eq. (18) (display) [SyncTeX line 258; construct on nearest line 256] |
| 70 | 19 | `λd` | U+03BB U+0064 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:259 | inline math, paragraph, Sec. "Unified Multi-Task Training Objective" |
| 71 | 19 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:259 | inline math, paragraph, Sec. "Unified Multi-Task Training Objective" |
| 72 | 20 | `λd` | U+03BB U+0064 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:259 | inline math, paragraph, Sec. "Unified Multi-Task Training Objective" |
| 73 | 20 | `suﬀiciently` | U+0073 U+0075 U+FB00 U+0069 U+0063 U+0069 U+0065 U+006E U+0074 U+006C U+0079 | LMRoman10-Regular@10.0 | (d) | 04_proposed_methodology.tex:259 | paragraph, Sec. "Unified Multi-Task Training Objective" |
| 74 | 20 | `eﬀicient` | U+0065 U+FB00 U+0069 U+0063 U+0069 U+0065 U+006E U+0074 | LMRoman10-Regular@10.0 | (d) | 04_proposed_methodology.tex:259 | paragraph, Sec. "Unified Multi-Task Training Objective" |
| 75 | 20 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:259 | inline math, paragraph, Sec. "Unified Multi-Task Training Objective" |
| 76 | 20 | `ηhead` | U+03B7 U+0068 U+0065 U+0061 U+0064 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:261 | inline math, paragraph, Sec. "Unified Multi-Task Training Objective" |
| 77 | 20 | `ηbody` | U+03B7 U+0062 U+006F U+0064 U+0079 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:261 | inline math, paragraph, Sec. "Unified Multi-Task Training Objective" [SyncTeX line 262; construct on nearest line 261] |
| 78 | 20 | `θbase` | U+03B8 U+0062 U+0061 U+0073 U+0065 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:274 | inline math, paragraph, Sec. "Two-Stage Training Protocol and Component Freezing" |
| 79 | 21 | `Mstudent(θ∗).` | U+004D U+0073 U+0074 U+0075 U+0064 U+0065 U+006E U+0074 U+0028 U+03B8 U+2217 U+0029 U+002E | CMSY10@10.0, CMR7@7.0, CMR10@10.0, CMMI10@10.0, CMSY7@7.0, LMRoman10-Regular@10.0 | (a): separated by a non-letter (bracket, operator) | 04_proposed_methodology.tex:283 | Algorithm 1 line |
| 80 | 21 | `M(θ)` | U+004D U+0028 U+03B8 U+0029 | CMSY10@10.0, CMR10@10.0, CMMI10@10.0 | (a): separated by a non-letter (bracket, operator) | 04_proposed_methodology.tex:285 | Algorithm 1 line |
| 81 | 21 | `θ` | U+03B8 | CMMI10@10.0 | Greek only | 04_proposed_methodology.tex:287 | Algorithm 1 line |
| 82 | 21 | `←θ` | U+2190 U+03B8 | CMSY10@10.0, CMMI10@10.0 | Greek only | 04_proposed_methodology.tex:287 | Algorithm 1 line |
| 83 | 21 | `−ηbase∇θLFasterRCNN` | U+2212 U+03B7 U+0062 U+0061 U+0073 U+0065 U+2207 U+03B8 U+004C U+0046 U+0061 U+0073 U+0074 U+0065 U+0072 U+0052 U+0043 U+004E U+004E | CMSY10@10.0, CMMI10@10.0, CMR7@7.0, CMMI7@7.0 | (a): Greek as subscript/superscript of Latin; Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:287 | Algorithm 1 line |
| 84 | 21 | `θbase` | U+03B8 U+0062 U+0061 U+0073 U+0065 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:289 | Algorithm 1 line |
| 85 | 21 | `←θ;` | U+2190 U+03B8 U+003B | CMSY10@10.0, CMMI10@10.0, LMRoman10-Regular@10.0 | Greek only | 04_proposed_methodology.tex:289 | Algorithm 1 line |
| 86 | 21 | `θbase;` | U+03B8 U+0062 U+0061 U+0073 U+0065 U+003B | CMMI10@10.0, CMR7@7.0, LMRoman10-Regular@10.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:291 | Algorithm 1 line |
| 87 | 21 | `ˆvi` | U+02C6 U+0076 U+0069 | CMR10@10.0, CMBX10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:298 | Algorithm 1 line |
| 88 | 21 | `ˆv⊤` | U+02C6 U+0076 U+22A4 | CMR10@10.0, CMBX10@10.0, CMSY7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:298 | Algorithm 1 line |
| 89 | 21 | `ˆvj.` | U+02C6 U+0076 U+006A U+002E | CMR10@10.0, CMBX10@10.0, CMMI7@7.0, LMRoman10-Regular@10.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:298 | Algorithm 1 line |
| 90 | 21 | `θ` | U+03B8 | CMMI10@10.0 | Greek only | 04_proposed_methodology.tex:304 | Algorithm 1 line |
| 91 | 21 | `←θ` | U+2190 U+03B8 | CMSY10@10.0, CMMI10@10.0 | Greek only | 04_proposed_methodology.tex:304 | Algorithm 1 line |
| 92 | 21 | `−η∇θLtotal` | U+2212 U+03B7 U+2207 U+03B8 U+004C U+0074 U+006F U+0074 U+0061 U+006C | CMSY10@10.0, CMMI10@10.0, CMMI7@7.0, CMR7@7.0 | (a): Greek as subscript/superscript of Latin; separated by a non-letter (bracket, operator) | 04_proposed_methodology.tex:304 | Algorithm 1 line |
| 93 | 21 | `Mstudent(θ∗).` | U+004D U+0073 U+0074 U+0075 U+0064 U+0065 U+006E U+0074 U+0028 U+03B8 U+2217 U+0029 U+002E | CMSY10@10.0, CMR7@7.0, CMR10@10.0, CMMI10@10.0, CMSY7@7.0, LMRoman10-Regular@10.0 | (a): separated by a non-letter (bracket, operator) | 04_proposed_methodology.tex:308 | Algorithm 1 line |
| 94 | 21 | `(λd` | U+0028 U+03BB U+0064 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:274 | inline math, paragraph, Sec. "Two-Stage Training Protocol and Component Freezing" |
| 95 | 22 | `θbase` | U+03B8 U+0062 U+0061 U+0073 U+0065 | CMMI9@7.1, CMR6@4.7 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:320 | Fig. 10 graphic (text inside the included figure PDF) [figure source fig1_pipeline_overview.tex L26] |
| 96 | 22 | `(γ∗=` | U+0028 U+03B3 U+2217 U+003D | LMRoman8-Regular@8.0, CMMI8@8.0, CMSY6@6.0, CMR8@8.0 | Greek only | 04_proposed_methodology.tex:321 | Fig. 10 caption |
| 97 | 22 | `θbase` | U+03B8 U+0062 U+0061 U+0073 U+0065 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:325 | inline math, paragraph, Sec. "End-to-End System Lifecycle and Deployment Pipeline" |
| 98 | 22 | `(λd` | U+0028 U+03BB U+0064 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:325 | inline math, paragraph, Sec. "End-to-End System Lifecycle and Deployment Pipeline" |
| 99 | 22 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:325 | inline math, paragraph, Sec. "End-to-End System Lifecycle and Deployment Pipeline" |
| 100 | 22 | `(γ∗` | U+0028 U+03B3 U+2217 | LMRoman10-Regular@10.0, CMMI10@10.0, CMSY7@7.0 | Greek only | 04_proposed_methodology.tex:325 | inline math, paragraph, Sec. "End-to-End System Lifecycle and Deployment Pipeline" |
| 101 | 25 | `(µ)` | U+0028 U+00B5 U+0029 | LMRoman10-Regular@10.0, CMMI10@10.0 | Greek only | 05_dataset_experimental_design.tex:90 | inline math, paragraph, Sec. "Support Set Construction and Multi-Seed Protocol" |
| 102 | 25 | `(σ)` | U+0028 U+03C3 U+0029 | LMRoman10-Regular@10.0, CMMI10@10.0 | Greek only | 05_dataset_experimental_design.tex:90 | inline math, paragraph, Sec. "Support Set Construction and Multi-Seed Protocol" |
| 103 | 26 | `oﬀicial` | U+006F U+FB00 U+0069 U+0063 U+0069 U+0061 U+006C | LMRoman8-Regular@8.0 | (d) | 05_dataset_experimental_design.tex:117 | Table 4 note |
| 104 | 27 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 06_implementation_details.tex:11 | Eq. (20) (display); large operators in this source: `\frac` `\left` `\right` `\sqrt` [source lines 11-13] |
| 105 | 27 | `�t` | U+FFFD U+0074 | CMEX10@10.0, CMMI10@10.0 | (c): U+FFFD | 06_implementation_details.tex:11 | Eq. (20) (display); large operators in this source: `\frac` `\left` `\right` `\sqrt` [source lines 11-13] |
| 106 | 27 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 06_implementation_details.tex:11 | Eq. (20) (display); large operators in this source: `\frac` `\left` `\right` `\sqrt` [source lines 11-13] |
| 107 | 27 | `ηbase` | U+03B7 U+0062 U+0061 U+0073 U+0065 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:14 | inline math, paragraph, Sec. "Backbone Architecture and Base Pre-Training" |
| 108 | 27 | `βEMA` | U+03B2 U+0045 U+004D U+0041 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:14 | inline math, paragraph, Sec. "Backbone Architecture and Base Pre-Training" |
| 109 | 28 | `ηbody` | U+03B7 U+0062 U+006F U+0064 U+0079 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:20 | Eq. (21) (display) [SyncTeX line 19; construct on nearest line 20] |
| 110 | 28 | `ηhead` | U+03B7 U+0068 U+0065 U+0061 U+0064 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:20 | Eq. (21) (display) [SyncTeX line 21; construct on nearest line 20] |
| 111 | 28 | `ηhead` | U+03B7 U+0068 U+0065 U+0061 U+0064 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:22 | inline math, paragraph, Sec. "Few-Shot Fine-Tuning Hyperparameters" [SyncTeX line 23; construct on nearest line 22] |
| 112 | 28 | `λd` | U+03BB U+0064 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:28 | Eq. (22) (display) [SyncTeX line 27; construct on nearest line 28] |
| 113 | 28 | `λt` | U+03BB U+0074 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:28 | Eq. (22) (display) [SyncTeX line 29; construct on nearest line 28] |
| 114 | 28 | `σ` | U+03C3 | CMMI10@10.0 | Greek only | 06_implementation_details.tex:30 | inline math, paragraph, Sec. "Few-Shot Fine-Tuning Hyperparameters" |
| 115 | 28 | `β` | U+03B2 | CMMI10@10.0 | Greek only | 06_implementation_details.tex:30 | inline math, paragraph, Sec. "Few-Shot Fine-Tuning Hyperparameters" |
| 116 | 28 | `αc` | U+03B1 U+0063 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:30 | inline math, paragraph, Sec. "Few-Shot Fine-Tuning Hyperparameters" |
| 117 | 28 | `eﬀiciency` | U+0065 U+FB00 U+0069 U+0063 U+0069 U+0065 U+006E U+0063 U+0079 | LMRoman10-Regular@10.0 | (d) | 06_implementation_details.tex:34 | paragraph, Sec. "Inference Optimization and Decision Thresholding" |
| 118 | 28 | `γconf` | U+03B3 U+0063 U+006F U+006E U+0066 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 06_implementation_details.tex:37 | inline math, list item, Sec. "Inference Optimization and Decision Thresholding" |
| 119 | 28 | `γ∗` | U+03B3 U+2217 | CMMI10@10.0, CMSY7@7.0 | Greek only | 06_implementation_details.tex:37 | inline math, list item, Sec. "Inference Optimization and Decision Thresholding" |
| 120 | 32 | `(µ)` | U+0028 U+00B5 U+0029 | LMRoman8-Bold@8.0, CMMI8@8.0 | Greek only | 07_results_comparative_analysis.tex:137 | Table 9 cell (row "Mean ()", column 1) |
| 121 | 32 | `(σ)` | U+0028 U+03C3 U+0029 | LMRoman8-Bold@8.0, CMMI8@8.0 | Greek only | 07_results_comparative_analysis.tex:138 | Table 9 cell (row "Std ()", column 1) |
| 122 | 32 | `σ` | U+03C3 | CMMI8@8.0 | Greek only | 07_results_comparative_analysis.tex:141 | Table 9 note |
| 123 | 32 | `(σ` | U+0028 U+03C3 | LMRoman10-Regular@10.0, CMMI10@10.0 | Greek only | 07_results_comparative_analysis.tex:144 | inline math, paragraph, Sec. "Cross-Seed Sensitivity and Stability Analysis" |
| 124 | 32 | `σ/` | U+03C3 U+002F | CMMI10@10.0 | Greek only | 07_results_comparative_analysis.tex:146 | inline math, paragraph, Sec. "Cross-Seed Sensitivity and Stability Analysis" |
| 125 | 34 | `(λd` | U+0028 U+03BB U+0064 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:12 | inline math, paragraph, Sec. "Component-Wise Progressive Dissection" |
| 126 | 34 | `(λt` | U+0028 U+03BB U+0074 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:12 | inline math, paragraph, Sec. "Component-Wise Progressive Dissection" |
| 127 | 34 | `(λd` | U+0028 U+03BB U+0064 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:14 | inline math, paragraph, Sec. "Component-Wise Progressive Dissection" |
| 128 | 34 | `(λt` | U+0028 U+03BB U+0074 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:14 | inline math, paragraph, Sec. "Component-Wise Progressive Dissection" |
| 129 | 34 | `(ηbody` | U+0028 U+03B7 U+0062 U+006F U+0064 U+0079 | LMRoman10-Regular@10.0, CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:16 | inline math, paragraph, Sec. "Component-Wise Progressive Dissection" |
| 130 | 34 | `0.1×ηhead),` | U+0030 U+002E U+0031 U+00D7 U+03B7 U+0068 U+0065 U+0061 U+0064 U+0029 U+002C | CMR10@10.0, CMMI10@10.0, CMSY10@10.0, CMR7@7.0, LMRoman10-Regular@10.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:16 | inline math, paragraph, Sec. "Component-Wise Progressive Dissection" |
| 131 | 34 | `(λd` | U+0028 U+03BB U+0064 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:16 | inline math, paragraph, Sec. "Component-Wise Progressive Dissection" |
| 132 | 34 | `(λt` | U+0028 U+03BB U+0074 | LMRoman10-Regular@10.0, CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:16 | inline math, paragraph, Sec. "Component-Wise Progressive Dissection" |
| 133 | 35 | `(λd=10)` | U+0028 U+03BB U+0064 U+003D U+0031 U+0030 U+0029 | LMRoman8-Regular@8.0, CMMI8@8.0, CMMI6@6.0, CMR8@8.0 | (a): Greek base + Latin subscript/superscript | 08_ablation_study.tex:35 | Table 11 cell (row "V3 (+Hint KD)", column 2) |
| 134 | 36 | `γconf.` | U+03B3 U+0063 U+006F U+006E U+0066 U+002E | CMMI10@10.0, CMR7@7.0, LMRoman10-Regular@10.0 | (a): Greek base + Latin subscript/superscript | 09_error_analysis_discussion.tex:6 | inline math, paragraph, Sec. "Confusion Matrix Diagnostics" |
| 135 | 37 | `γ∗` | U+03B3 U+2217 | CMMI8@8.0, CMSY6@6.0 | Greek only | 09_error_analysis_discussion.tex:61 | Table 12 note |
| 136 | 42 | `γ∗` | U+03B3 U+2217 | CMMI9@7.1, CMSY6@4.7 | Greek only | 10_deployment_considerations.tex:44 | Fig. 17 graphic (text inside the included figure PDF) [figure source fig6_deployment_pipeline.tex L46] |
| 137 | 42 | `(γ∗=` | U+0028 U+03B3 U+2217 U+003D | LMRoman8-Regular@8.0, CMMI8@8.0, CMSY6@6.0, CMR8@8.0 | Greek only | 10_deployment_considerations.tex:45 | Fig. 17 caption |
| 138 | 42 | `(γ∗` | U+0028 U+03B3 U+2217 | LMRoman10-Regular@10.0, CMMI10@10.0, CMSY7@7.0 | Greek only | 10_deployment_considerations.tex:52 | inline math, list item, Sec. "Multi-Frame Decision Logic and Rejection Actuation (Proposed Design)" |
| 139 | 43 | `�` | U+FFFD | CMEX10@10.0 | (c): U+FFFD | 11_limitations_future_work.tex:4 | paragraph, Sec. "Limitations and Future Work"; large operators in this source: `\widetilde` |
| 140 | 43 | `λd` | U+03BB U+0064 | CMMI10@10.0, CMMI7@7.0 | (a): Greek base + Latin subscript/superscript | 11_limitations_future_work.tex:4 | inline math, paragraph, Sec. "Limitations and Future Work" [SyncTeX gave 12_conclusion.tex:1; construct found in 11_limitations_future_work.tex:4 (same page)] |
| 141 | 48 | `(aﬀili-` | U+0028 U+0061 U+FB00 U+0069 U+006C U+0069 U+002D | LMRoman8-Regular@8.0 | (d) | main_ijprai_rewritten.tex:175 | paragraph, Sec. "Biographical Sketch and Photo" |
| 142 | 48 | `(aﬀili-` | U+0028 U+0061 U+FB00 U+0069 U+006C U+0069 U+002D | LMRoman8-Regular@8.0 | (d) | main_ijprai_rewritten.tex:176 | paragraph, Sec. "Biographical Sketch and Photo" |

## Appendix B. Tokens that pdfminer.six returns differently (40)

The other 107 listed pdfminer.six tokens are identical to rows in Appendix A. The differences are the CMEX glyphs (ASCII or `(cid:N)` where PyMuPDF gives U+FFFD) and a few token boundaries.

| # | Page | Token | Code points | Font @ size (pt) | Class | Source file:line | Location |
|---|---|---|---|---|---|---|---|
| 1 | 6 | `[` | U+005B | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 03_problem_formulation.tex:31 | Eq. (5) (display); large operators in this source: `\bigcup` [source lines 31-33] |
| 2 | 7 | `fθ∗` | U+0066 U+03B8 U+2217 | CMMI10@10.0, CMMI7@7.0, CMSY5@5.0 | (a): Greek as subscript/superscript of Latin | 03_problem_formulation.tex:34 | inline math, list item, Sec. "Two-Stage Training Protocol" |
| 3 | 7 | `X` | U+0058 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 03_problem_formulation.tex:45 | Eq. (6) (display); large operators in this source: `\frac` `\sum` [source lines 45-47] |
| 4 | 7 | `X` | U+0058 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 03_problem_formulation.tex:50 | Eq. (7) (display); large operators in this source: `\frac` `\sum` [source lines 50-52] |
| 5 | 8 | `P` | U+0050 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 03_problem_formulation.tex:60 | Eq. (9) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 60-62] |
| 6 | 8 | `ˆci` | U+02C6 U+0063 U+0069 | CMR10@10.0, CMMI10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 03_problem_formulation.tex:60 | Eq. (9) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 60-62] |
| 7 | 8 | `γconf` | U+03B3 U+0063 U+006F U+006E U+0066 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 03_problem_formulation.tex:61 | Eq. (9) (display) [SyncTeX line 62; construct on nearest line 61] |
| 8 | 12 | `eX` | U+0065 U+0058 | CMEX10@10.0, CMMI10@10.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:86 | paragraph, Sec. "Instance-Level Sample Synthesis"; large operators in this source: `\widetilde` |
| 9 | 12 | `IoU(˜bi,` | U+0049 U+006F U+0055 U+0028 U+02DC U+0062 U+0069 U+002C | CMR10@10.0, CMMI10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:87 | Eq. (11) (display) [source lines 87-89] |
| 10 | 12 | `˜bj)` | U+02DC U+0062 U+006A U+0029 | CMR10@10.0, CMMI10@10.0, CMMI7@7.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:87 | Eq. (11) (display) [source lines 87-89] |
| 11 | 13 | `eCi` | U+0065 U+0043 U+0069 | CMEX9@7.0, CMMI9@7.1, CMMI6@4.7 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:73 | Fig. 4a graphic (text inside the included figure PDF) [figure source fig_supp4a_synth_perturb.tex] |
| 12 | 13 | `eX` | U+0065 U+0058 | CMEX9@7.0, CMMI9@7.1 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:78 | Fig. 4b graphic (text inside the included figure PDF) [figure source fig_supp4b_synth_canvas.tex] |
| 13 | 13 | `eX` | U+0065 U+0058 | CMEX9@7.0, CMMI9@7.1 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:78 | Fig. 4b graphic (text inside the included figure PDF) [figure source fig_supp4b_synth_canvas.tex] |
| 14 | 17 | `"` | U+0022 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 15 | 17 | `#` | U+0023 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 16 | 17 | `P` | U+0050 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 17 | 17 | `BX` | U+0042 U+0058 | CMMI7@7.0, CMEX10@10.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 18 | 17 | `LX` | U+004C U+0058 | CMMI7@7.0, CMEX10@10.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 19 | 17 | `(cid:13)` |  + cid 13 | CMEX10@10.0 | (c): (cid:N), no mapping | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 20 | 17 | `(cid:13)` |  + cid 13 | CMEX10@10.0 | (c): (cid:N), no mapping | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 21 | 17 | `(cid:13)FS,b` | U+0046 U+0053 U+002C U+0062 + cid 13 | CMEX10@10.0, CMBX10@10.0, CMMI7@7.0 | (c): (cid:N), no mapping | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 22 | 17 | `(cid:13)` |  + cid 13 | CMEX10@10.0 | (c): (cid:N), no mapping | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 23 | 17 | `(cid:13)` |  + cid 13 | CMEX10@10.0 | (c): (cid:N), no mapping | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 24 | 17 | `(cid:13)` |  + cid 13 | CMEX10@10.0 | (c): (cid:N), no mapping | 04_proposed_methodology.tex:193 | Eq. (15) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 193-196] |
| 25 | 17 | `P\|C\|` | U+0050 U+007C U+0043 U+007C | CMEX10@10.0, CMSY7@7.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:225 | Eq. (16) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 225-228] |
| 26 | 18 | `X` | U+0058 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:233 | Eq. (17) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 233-236] |
| 27 | 18 | `Dcos(ˆva,` | U+0044 U+0063 U+006F U+0073 U+0028 U+02C6 U+0076 U+0061 U+002C | CMSY10@10.0, CMR7@7.0, CMR10@10.0, CMBX10@10.0, CMMI7@7.0, CMMI10@10.0 | (f): math accent as spacing character + Latin | 04_proposed_methodology.tex:233 | Eq. (17) (display); large operators in this source: `\frac` `\left` `\right` `\sum` [source lines 233-236] |
| 28 | 19 | `P` | U+0050 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 04_proposed_methodology.tex:252 | paragraph, Sec. "Unified Multi-Task Training Objective"; large operators in this source: `\sum` |
| 29 | 21 | `ηbase∇θLFasterRCNN` | U+03B7 U+0062 U+0061 U+0073 U+0065 U+2207 U+03B8 U+004C U+0046 U+0061 U+0073 U+0074 U+0065 U+0072 U+0052 U+0043 U+004E U+004E | CMMI10@10.0, CMR7@7.0, CMSY10@10.0, CMMI7@7.0 | (a): Greek as subscript/superscript of Latin; Greek base + Latin subscript/superscript | 04_proposed_methodology.tex:287 | Algorithm 1 line |
| 30 | 21 | `θ;` | U+03B8 U+003B | CMMI10@10.0, LMRoman10-Regular@10.0 | Greek only | 04_proposed_methodology.tex:289 | Algorithm 1 line |
| 31 | 21 | `θ` | U+03B8 | CMMI10@10.0 | Greek only | 04_proposed_methodology.tex:304 | Algorithm 1 line |
| 32 | 21 | `θ` | U+03B8 | CMMI10@10.0 | Greek only | 04_proposed_methodology.tex:304 | Algorithm 1 line |
| 33 | 21 | `η∇θLtotal` | U+03B7 U+2207 U+03B8 U+004C U+0074 U+006F U+0074 U+0061 U+006C | CMMI10@10.0, CMSY10@10.0, CMMI7@7.0, CMR7@7.0 | (a): Greek as subscript/superscript of Latin; separated by a non-letter (bracket, operator) | 04_proposed_methodology.tex:304 | Algorithm 1 line |
| 34 | 22 | `(γ∗` | U+0028 U+03B3 U+2217 | LMRoman10-Regular@10.0, CMMI10@10.0, CMSY7@7.0 | Greek only | 04_proposed_methodology.tex:325 | inline math, paragraph, Sec. "End-to-End System Lifecycle and Deployment Pipeline" |
| 35 | 27 | `(cid:18)` |  + cid 18 | CMEX10@10.0 | (c): (cid:N), no mapping | 06_implementation_details.tex:11 | Eq. (20) (display); large operators in this source: `\frac` `\left` `\right` `\sqrt` [source lines 11-13] |
| 36 | 27 | `r` | U+0072 | CMEX10@10.0 | (c): CMEX glyph read as ASCII | 06_implementation_details.tex:11 | Eq. (20) (display); large operators in this source: `\frac` `\left` `\right` `\sqrt` [source lines 11-13] |
| 37 | 27 | `(cid:19)` |  + cid 19 | CMEX10@10.0 | (c): (cid:N), no mapping | 06_implementation_details.tex:11 | Eq. (20) (display); large operators in this source: `\frac` `\left` `\right` `\sqrt` [source lines 11-13] |
| 38 | 36 | `γconf` | U+03B3 U+0063 U+006F U+006E U+0066 | CMMI10@10.0, CMR7@7.0 | (a): Greek base + Latin subscript/superscript | 09_error_analysis_discussion.tex:6 | inline math, paragraph, Sec. "Confusion Matrix Diagnostics" |
| 39 | 42 | `(γ∗` | U+0028 U+03B3 U+2217 | LMRoman10-Regular@10.0, CMMI10@10.0, CMSY7@7.0 | Greek only | 10_deployment_considerations.tex:52 | inline math, list item, Sec. "Multi-Frame Decision Logic and Rejection Actuation (Proposed Design)" |
| 40 | 43 | `eX` | U+0065 U+0058 | CMEX10@10.0, CMMI10@10.0 | (c): CMEX glyph read as ASCII | 11_limitations_future_work.tex:4 | paragraph, Sec. "Limitations and Future Work"; large operators in this source: `\widetilde` |

## Appendix C. Tokens that pdftotext returns differently (32)

pdftotext gives no font or position, so these rows have no source column. The unmapped CMEX glyphs are absent from its output.

| Page | Token (pdftotext) | Code points | Class | Line as extracted |
|---|---|---|---|---|
| 7 | `fθ∗` | U+0066 U+03B8 U+2217 | a | `Base classes are included because training on novel instances alone can cause representati` |
| 8 | `cˆi` | U+0063 U+02C6 U+0069 | f | `j∈Iclean 1 [∃ cˆi ∈ Cnovel with score(cˆi) ≥ γconf ] \|Iclean\|` |
| 8 | `score(cˆi)` | U+0073 U+0063 U+006F U+0072 U+0065 U+0028 U+0063 U+02C6 U+0069 U+0029 | f | `j∈Iclean 1 [∃ cˆi ∈ Cnovel with score(cˆi) ≥ γconf ] \|Iclean\|` |
| 8 | `γconf` | U+03B3 U+0063 U+006F U+006E U+0066 | a | `j∈Iclean 1 [∃ cˆi ∈ Cnovel with score(cˆi) ≥ γconf ] \|Iclean\|` |
| 12 | `IoU(˜bi,` | U+0049 U+006F U+0055 U+0028 U+02DC U+0062 U+0069 U+002C | f | `IoU(˜bi, ˜bj) = 0, ∀ j < i` |
| 12 | `˜bj)` | U+02DC U+0062 U+006A U+0029 | f | `IoU(˜bi, ˜bj) = 0, ∀ j < i` |
| 14 | `ℓ2normalized` | U+2113 U+0032 U+006E U+006F U+0072 U+006D U+0061 U+006C U+0069 U+007A U+0065 U+0064 | f | `which gives a compact 1024-dimensional embedding vi. From vi, the vector is ℓ2normalized (` |
| 14 | `(vˆi` | U+0028 U+0076 U+02C6 U+0069 | f | `which gives a compact 1024-dimensional embedding vi. From vi, the vector is ℓ2normalized (` |
| 18 | `∥vˆ∥2` | U+2225 U+0076 U+02C6 U+2225 U+0032 | f | `Unit Hypersphere ∥vˆ∥2 = 1, Margin m = 0.3` |
| 18 | `vˆi` | U+0076 U+02C6 U+0069 | f | `To further enforce discrete class separation between visually adjacent container categorie` |
| 18 | `Dcos(vˆa,` | U+0044 U+0063 U+006F U+0073 U+0028 U+0076 U+02C6 U+0061 U+002C | f | `max (0, Dcos(vˆa, vˆp) − Dcos(vˆa, vˆn) + m)` |
| 18 | `vˆp)` | U+0076 U+02C6 U+0070 U+0029 | f | `max (0, Dcos(vˆa, vˆp) − Dcos(vˆa, vˆn) + m)` |
| 18 | `Dcos(vˆa,` | U+0044 U+0063 U+006F U+0073 U+0028 U+0076 U+02C6 U+0061 U+002C | f | `max (0, Dcos(vˆa, vˆp) − Dcos(vˆa, vˆn) + m)` |
| 18 | `vˆn)` | U+0076 U+02C6 U+006E U+0029 | f | `max (0, Dcos(vˆa, vˆp) − Dcos(vˆa, vˆn) + m)` |
| 18 | `vˆi⊤vˆj` | U+0076 U+02C6 U+0069 U+22A4 U+0076 U+02C6 U+006A | f | `(yp = ya), the algorithm identifies all negative instances n (yn ≠ ya) that satisfy San <` |
| 19 | `∇θ` | U+2207 U+03B8 | G | `∇θ Ltotal` |
| 20 | `coeﬀicient` | U+0063 U+006F U+0065 U+FB00 U+0069 U+0063 U+0069 U+0065 U+006E U+0074 | d | `validation grid search. Setting the hint distillation scaling parameter to λd = 10.0 provi` |
| 21 | `ηbase∇θLFasterRCNN` | U+03B7 U+0062 U+0061 U+0073 U+0065 U+2207 U+03B8 U+004C U+0046 U+0061 U+0073 U+0074 U+0065 U+0072 U+0052 U+0043 U+004E U+004E | a | `3: for epoch = 1 to Ebase do 4: Update θ ← θ − ηbase∇θLFasterRCNN on Dbase (AdamW, RFS t=0` |
| 21 | `θ;` | U+03B8 U+003B | G | `6: Save Teacher: θbase ← θ; freeze all Teacher parameters. 7: Phase 2: Few-Shot Adaptation` |
| 21 | `vˆi` | U+0076 U+02C6 U+0069 | f | `Normalize: vˆi ← vi/∥vi∥2; compute similarity S, Sij = vˆi⊤vˆj.` |
| 21 | `vˆi⊤vˆj.` | U+0076 U+02C6 U+0069 U+22A4 U+0076 U+02C6 U+006A U+002E | f | `Normalize: vˆi ← vi/∥vi∥2; compute similarity S, Sij = vˆi⊤vˆj.` |
| 21 | `θ` | U+03B8 | G | `Compute Ltri (Eq. 17); update: θ ← θ − η∇θLtotal (body lr 0.1×).` |
| 21 | `θ` | U+03B8 | G | `Compute Ltri (Eq. 17); update: θ ← θ − η∇θLtotal (body lr 0.1×).` |
| 21 | `η∇θLtotal` | U+03B7 U+2207 U+03B8 U+004C U+0074 U+006F U+0074 U+0061 U+006C | a | `Compute Ltri (Eq. 17); update: θ ← θ − η∇θLtotal (body lr 0.1×).` |
| 22 | `(γc∗onf` | U+0028 U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `Panel (a) of Fig. 10 covers base pre-training and qualification. Phase 0 takes the base co` |
| 28 | `γc∗onf` | U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `(2) Operational Confidence Selection: On the validation set, we evaluate precision-recall ` |
| 36 | `γconf` | U+03B3 U+0063 U+006F U+006E U+0066 | a | `To study failure modes and confusion between categories, we examine confusion matrices on ` |
| 37 | `γc∗onf` | U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `Note: Discrete confusion tallies and escaped defect counts evaluated on the 25 held-out te` |
| 42 | `γc∗onf` | U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `Operating Gate γc∗onf = 0.60` |
| 42 | `(γc∗onf` | U+0028 U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `• Edge AI Inference & Consensus: Extreme R-CNN Inference runs at 896 × 896 resolution (mea` |
| 48 | `(aﬀiliated` | U+0028 U+0061 U+FB00 U+0069 U+006C U+0069 U+0061 U+0074 U+0065 U+0064 | d | `Mohammed Thameem Sulthan M is pursuing the B.Tech. degree in Artificial Intelligence and D` |
| 48 | `(aﬀiliated` | U+0028 U+0061 U+FB00 U+0069 U+006C U+0069 U+0061 U+0074 U+0065 U+0064 | d | `Lingesh N is pursuing the B.Tech. degree in Artificial Intelligence and Data Science at St` |

## Appendix D. Non-ASCII characters in the text layer, by tool

| Code point | Char | Name | PyMuPDF | pdfminer.six | pdftotext |
|---|---|---|---|---|---|
| U+00A9 | © | copyright sign | 1 | 1 | 1 |
| U+00B1 | ± | plus-minus sign | 120 | 120 | 120 |
| U+00B5 | µ | micro sign | 2 | 2 | 2 |
| U+00B7 | · | middle dot | 5 | 5 | 5 |
| U+00D7 | × | multiplication sign | 54 | 54 | 54 |
| U+00E1 | á | latin small letter a with acute | 2 | 2 | 2 |
| U+010D | č | latin small letter c with caron | 4 | 4 | 4 |
| U+0160 | Š | latin capital letter s with caron | 1 | 1 | 1 |
| U+017E | ž | latin small letter z with caron | 1 | 1 | 1 |
| U+02C6 | ˆ | modifier letter circumflex accent | 14 | 14 | 14 |
| U+02DC | ˜ | small tilde | 2 | 2 | 2 |
| U+0338 | (combining) | combining long solidus overlay | 1 | 1 | 1 |
| U+03B1 | α | greek small letter alpha | 2 | 2 | 2 |
| U+03B2 | β | greek small letter beta | 3 | 3 | 3 |
| U+03B3 | γ | greek small letter gamma | 11 | 11 | 11 |
| U+03B7 | η | greek small letter eta | 12 | 12 | 12 |
| U+03B8 | θ | greek small letter theta | 19 | 19 | 19 |
| U+03BB | λ | greek small letter lamda | 38 | 38 | 38 |
| U+03C1 | ρ | greek small letter rho | 1 | 1 | 1 |
| U+03C3 | σ | greek small letter sigma | 7 | 7 | 7 |
| U+03C4 | τ | greek small letter tau | 3 | 3 | 3 |
| U+2013 | – | en dash | 71 | 71 | 71 |
| U+2014 | — | em dash | 3 | 3 | 3 |
| U+2019 | ’ | right single quotation mark | 10 | 10 | 10 |
| U+201C | “ | left double quotation mark | 1 | 1 | 1 |
| U+201D | ” | right double quotation mark | 1 | 1 | 1 |
| U+2022 | • | bullet | 6 | 6 | 6 |
| U+2113 | ℓ | script small l | 3 | 3 | 3 |
| U+2190 | ← | leftwards arrow | 4 | 4 | 4 |
| U+2192 | → | rightwards arrow | 7 | 7 | 7 |
| U+21D2 | ⇒ | rightwards double arrow | 1 | 1 | 1 |
| U+2200 | ∀ | for all | 1 | 1 | 1 |
| U+2203 | ∃ | there exists | 1 | 1 | 1 |
| U+2205 | ∅ | empty set | 2 | 2 | 2 |
| U+2207 | ∇ | nabla | 3 | 3 | 3 |
| U+2208 | ∈ | element of | 39 | 39 | 39 |
| U+2211 | ∑ | n-ary summation | 1 | 1 | 1 |
| U+2212 | − | minus sign | 7 | 7 | 7 |
| U+2217 | ∗ | asterisk operator | 14 | 14 | 14 |
| U+221A | √ | square root | 1 | 1 | 1 |
| U+2225 | ∥ | parallel to | 18 | 18 | 18 |
| U+2229 | ∩ | intersection | 1 | 1 | 1 |
| U+222A | ∪ | union | 2 | 2 | 2 |
| U+223C | ∼ | tilde operator | 4 | 4 | 4 |
| U+2264 | ≤ | less-than or equal to | 12 | 12 | 12 |
| U+2265 | ≥ | greater-than or equal to | 6 | 6 | 6 |
| U+226A | ≪ | much less-than | 1 | 1 | 1 |
| U+2282 | ⊂ | subset of | 1 | 1 | 1 |
| U+2296 | ⊖ | circled minus | 2 | 2 | 2 |
| U+2297 | ⊗ | circled times | 2 | 2 | 2 |
| U+22A4 | ⊤ | down tack | 3 | 3 | 3 |
| U+FB00 | ﬀ | latin small ligature ff | 8 | 8 | 8 |
| U+FFFD | � | replacement character | 26 | 0 | 0 |

## Appendix E. Greek constructs in the source

`notation.tex` definitions are left out. File names are relative to `manuscript/sections_rewritten/` or `manuscript/figures/src/`.

| Letter | Construct in source | Uses | Source lines |
|---|---|---|---|
| alpha | `\alpha_c` | 2 | 04_proposed_methodology.tex:86, 06_implementation_details.tex:30 |
| beta | `\beta` | 2 | 04_proposed_methodology.tex:86, 06_implementation_details.tex:30 |
| beta | `\beta_{\mathrm{EMA}}` | 1 | 06_implementation_details.tex:14 |
| eta | `\eta` | 1 | 04_proposed_methodology.tex:304 |
| eta | `\eta_{\mathrm{base}}` | 2 | 04_proposed_methodology.tex:287, 06_implementation_details.tex:14 |
| eta | `\eta_{\mathrm{body}}` | 4 | 04_proposed_methodology.tex:166, 04_proposed_methodology.tex:261, 06_implementation_details.tex:20, 08_ablation_study.tex:16 |
| eta | `\eta_{\mathrm{head}}` | 5 | 04_proposed_methodology.tex:166, 04_proposed_methodology.tex:261, 06_implementation_details.tex:20, 06_implementation_details.tex:22, 08_ablation_study.tex:16 |
| gamma | `\gamma^*` | 2 | 04_proposed_methodology.tex:321, 10_deployment_considerations.tex:45 |
| gamma | `\gamma^*_{\mathrm{conf}}` | 1 | fig6_deployment_pipeline.tex:46 |
| gamma | `\gamma_{\mathrm{conf}}` | 4 | 03_problem_formulation.tex:58, 03_problem_formulation.tex:61, 06_implementation_details.tex:37, 09_error_analysis_discussion.tex:6 |
| gamma | `\gamma_{\mathrm{conf}}^*` | 4 | 04_proposed_methodology.tex:325, 06_implementation_details.tex:37, 09_error_analysis_discussion.tex:61, 10_deployment_considerations.tex:52 |
| lambda | `\lambda_d` | 22 | 01_introduction.tex:20 (x2), 04_proposed_methodology.tex:32, 04_proposed_methodology.tex:36, 04_proposed_methodology.tex:59, 04_proposed_methodology.tex:199, 04_proposed_methodology.tex:248, 04_proposed_methodology.tex:252, 04_proposed_methodology.tex:256, 04_proposed_methodology.tex:259 (x2), 04_proposed_methodology.tex:274, 04_proposed_methodology.tex:325, 06_implementation_details.tex:28, 08_ablation_study.tex:12, 08_ablation_study.tex:14, 08_ablation_study.tex:16, 08_ablation_study.tex:35, 11_limitations_future_work.tex:4, fig3_loss_flow.tex:39, fig_supp2b_hint_loss.tex:31, fig_supp2b_hint_loss.tex:38 |
| lambda | `\lambda_t` | 16 | 01_introduction.tex:20 (x2), 04_proposed_methodology.tex:32, 04_proposed_methodology.tex:36, 04_proposed_methodology.tex:58, 04_proposed_methodology.tex:248, 04_proposed_methodology.tex:252, 04_proposed_methodology.tex:256, 04_proposed_methodology.tex:259 (x2), 04_proposed_methodology.tex:325, 06_implementation_details.tex:28, 08_ablation_study.tex:12, 08_ablation_study.tex:14, 08_ablation_study.tex:16, fig3_loss_flow.tex:44 |
| mu | `\mu` | 2 | 05_dataset_experimental_design.tex:90, 07_results_comparative_analysis.tex:137 |
| rho | `\rho_{\mathrm{base}}` | 1 | 03_problem_formulation.tex:53 |
| sigma | `\sigma` | 7 | 04_proposed_methodology.tex:86, 05_dataset_experimental_design.tex:90, 06_implementation_details.tex:30, 07_results_comparative_analysis.tex:138, 07_results_comparative_analysis.tex:141, 07_results_comparative_analysis.tex:144, 07_results_comparative_analysis.tex:146 |
| tau | `\tau` | 3 | 03_problem_formulation.tex:48 (x3) |
| theta | `\theta` | 11 | 03_problem_formulation.tex:29 (x2), 04_proposed_methodology.tex:285, 04_proposed_methodology.tex:287 (x3), 04_proposed_methodology.tex:289, 04_proposed_methodology.tex:304 (x3), fig3_loss_flow.tex:66 |
| theta | `\theta^*` | 3 | 03_problem_formulation.tex:34, 04_proposed_methodology.tex:283, 04_proposed_methodology.tex:308 |
| theta | `\theta_{\mathrm{base}}` | 5 | 04_proposed_methodology.tex:274, 04_proposed_methodology.tex:289, 04_proposed_methodology.tex:291, 04_proposed_methodology.tex:325, fig1_pipeline_overview.tex:26 |
