# Flag 2, Step 2: safe fixes (fix report)

Date: 2026-11-13. Follows `MATH_FLAG_DIAGNOSIS.md` in this folder.

## Result in brief

1. **pdfLaTeX is now available here**, as a portable TeX Live 2026 (TinyTeX) unpacked in `working\pdflatex_portable\`. Nothing was installed system-wide. The paper compiles with it: 48 pages, 0 errors, 0 undefined references, 0 overfull boxes. All 98 labels have the same numbers and fall on the same pages as in the Tectonic build.
2. **In the pdfLaTeX build class d (ligature) is gone: 8 to 0. Class c (unmapped operators) falls from 26 to 3.** The 3 that remain are inside the Fig. 4a and 4b figure PDFs.
3. **One source change was applied**, and it changes nothing on the page: a pdfLaTeX-only mapping file for the large operators (`cmex-tounicode.tex`, read from the `\ifPDFTeX` block). The pdfLaTeX PDFs before and after it are pixel-identical on all 48 pages. The Tectonic PDF is unchanged in rendering and in text.
4. **Class a is unchanged in every build: 69 Greek-with-Latin tokens.** No safe fix exists for it, because it is the notation itself. It is the subject of Step 3.
5. **Three things need your decision** (section 5). None was applied.

## 1. Checks required by the rules

| Check | Result |
|---|---|
| Tectonic build | exit 0, 48 pages, 0 errors, 0 undefined references or citations |
| New warnings (Tectonic) | none; the warning lines of the log before and after are identical |
| Numbering | unchanged against the baseline label list |
| Value-integrity script, whole paper | **PASS** (`integrity_after_step2.txt`) |
| Tables 6-13 and Figs. 12-16 in source | byte-identical (all 13 environments) |
| `ws-ijprai.cls`, `ws-ijprai.bst` | not edited |
| Tectonic PDF before and after | 0 pages differ in rendering (150 dpi), 0 pages differ in word sequence |
| Notation, wording, numbers, tables, citations, labels | not changed |

Commits: manuscript `118ad65` (before) and `ac7e162` (after). Project repo `34373ab` (before) and the commit that adds this report (after).

## 2. Source lines changed

**`manuscript/main_ijprai_rewritten.tex`**, 2 lines added inside the existing `\ifPDFTeX` block (now lines 11-12):

```latex
  \pdfgentounicode=1
  % Large operators (sums, unions, tall brackets): plain Unicode operator, no variation selector.
  \IfFileExists{cmex-tounicode.tex}{\input{cmex-tounicode}}{}
\fi
```

**`manuscript/cmex-tounicode.tex`**, new file, 8 comment lines and 96 mapping lines of this form:

```latex
\pdfglyphtounicode{summationdisplay}{2211}
\pdfglyphtounicode{uniondisplay}{22C3}
\pdfglyphtounicode{tildewide}{02DC}
\pdfglyphtounicode{vextenddouble}{2225}
```

No other file was edited.

**Why it was needed.** Current LaTeX already gives the large operators a Unicode value under pdfLaTeX, but it adds a variation selector (U+FE01 to U+FE04) after each one to record the glyph's size, and it maps the pieces of tall norm bars to a combining mark (U+20E6). In this paper that put 17 variation selectors and 6 combining marks into the text layer. A variation selector is an invisible code point. Your rule 1 excludes invisible characters, and a text-integrity checker may count them. The new file maps each sized glyph to the visible operator character alone: a display sum extracts as `∑` (U+2211) and nothing else. The list is the LaTeX kernel's own list (`glyphtounicode-cmex.tex`) with the selector removed, plus the two bar pieces.

**If you compile on Overleaf:** upload `cmex-tounicode.tex` next to the main file. If it is missing the paper still compiles (the line is guarded), and the text layer falls back to the variation-selector form.

## 3. Step 2 item by item

### Item 1. The `\ifPDFTeX` block in the pdfLaTeX build

Confirmed working. `cmap` and `glyphtounicode` load without error, the class compiles, and `\renewcommand{\rmdefault}{lmr}` takes effect: the body text is set in Latin Modern Roman in the pdfLaTeX PDF.

Counts are characters, given as PyMuPDF / pdfminer.six. "Before" for pdfLaTeX is the source as it stood at `118ad65`.

| Count | Tectonic | pdfLaTeX, block removed (test) | pdfLaTeX before Step 2 | **pdfLaTeX after Step 2** |
|---|---|---|---|---|
| **Class a:** tokens with Greek + Latin letters | 69 / 69 | 69 / 70 | 69 / 70 | **69 / 70** |
| **Class b:** math alphanumerics | 0 / 0 | 0 / 0 | 0 / 0 | **0 / 0** |
| **Class c:** U+FFFD replacement characters | 26 / 0 | 3 / 0 | 3 / 0 | **3 / 0** |
| **Class c:** unmapped `(cid:N)` | 0 / 8 | 0 / 0 | 0 / 0 | **0 / 0** |
| **Class c:** CMEX glyph read as an ASCII letter | 0 / 15 | 0 / 3 | 0 / 3 | **0 / 3** |
| Variation selectors U+FE00-FE0F | 0 / 0 | 17 / 17 | 17 / 17 | **0 / 0** |
| Combining marks U+20D0-20FF | 0 / 0 | 6 / 6 | 6 / 6 | **0 / 0** |
| **Class d:** ligature forms U+FB00-FB06 | 8 / 8 | 0 / 0 | 0 / 0 | **0 / 0** |
| **Class e:** Greek in a non-math font | 0 / 0 | 0 / 0 | 0 / 0 | **0 / 0** |
| Private-use code points | 0 / 0 | 0 / 0 | 0 / 0 | **0 / 0** |
| Zero-width, control, format characters | 0 / 0 | 0 / 0 | 0 / 0 | **0 / 0** |
| Accent characters from math `\hat`, `\tilde` (class f) | 16 / 16 | 18 / 18 | 18 / 18 | **18 / 18** |
| Accent characters split from letters in reference names | 0 / 0 | 8 / 8 | 8 / 8 | **8 / 8** |
| Precomposed accented Latin letters (á, č, Š, ž) | 8 / 8 | 0 / 0 | 0 / 0 | **0 / 0** |

Class a is 70 in pdfminer.six for the pdfLaTeX builds because it joins `γ∗` and `conf` into one token in one place; the Greek letters themselves are the same 96 in every build.

Three things in this table should be said plainly:

- **The block is not what removes classes c and d on this TeX Live.** The column "block removed" is identical to the column "before Step 2". LaTeX kernels from 2021 onward load the same mappings by default. The block matters on an older installation, which I could not test. It does no harm, so I left it in place.
- **3 unmapped glyphs remain in the pdfLaTeX build.** They are the three `\widetilde` accents inside Fig. 4a and Fig. 4b (page 13). Those figures are separate PDFs compiled with Tectonic and embedded as they are, so the main-file mapping does not reach them. See decision D2.
- **The pdfLaTeX build has one text-layer fault that the Tectonic build does not.** Four author names in the references extract with the accent as a separate character: `Boˇziˇc`, `Skoˇcaj` (twice), `ˇSela`, `Skvarˇc`, `Doll´ar` (twice). 8 accent characters on pages 45 and 46. The page looks correct. See decision D1.

One more pdfLaTeX-only detail: the underscore in `\mathrm{rpn\_cls}`, `\mathrm{box\_reg}`, `eval_every` and `dataset_sources.md` is drawn as a rule, so it extracts as a space (`Lrpn cls`). It is not a replaced character, and D1 would also correct it.

### Item 2. Subscript and superscript labels

Confirmed consistent. Nothing was changed, and nothing would change the look.

| Form | Uses | Assessment |
|---|---|---|
| `_{\mathrm{word}}` (head, body, base, conf, EMA, hint, tri, total, syn, ...) | 183 | standard for word labels |
| `\text{...}`, `\textrm{...}`, `\mathit{...}` as a label | 0 | none to align |
| Bare two-letter italic subscript | 23 | all are index pairs: `D_{an}`, `D_{ap}`, `S_{an}`, `S_{ap}`, `S_{ij}` (anchor, positive, negative; i, j). Italic is the standard form for indices. |

One inconsistency is in the notation itself, not in the form of the label, and changing it would alter visible content, so it is listed as decision D3.

### Item 3. Greek outside math (class e)

None exists, in any build. There is no sentence to show and nothing to approve.

### Item 4. Final text layer of the pdfLaTeX build

| Requirement | Result |
|---|---|
| No private-use code points | **Confirmed:** 0 |
| No mismapped ligatures | **Confirmed:** 0. "difficulties", "sufficiently", "official", "efficiency", "affiliated" extract as plain letters |
| No replacement characters | **Not fully met: 3 remain**, all inside Fig. 4a and 4b (PyMuPDF gives U+FFFD, pdfminer.six gives the letter `e`). The body of the paper has none. |
| No invisible characters | **Confirmed after the fix:** 0 variation selectors, 0 zero-width or format characters |

## 4. The two PDFs are not the same page layout

You should know this before choosing which PDF to submit. The layout rounds were verified on the Tectonic PDF. The pdfLaTeX PDF has the same 48 pages, the same numbering and the same page for every label, but it is a different typesetting run:

- Line breaks and hyphenation differ in places (for example page 6 "in-termediate" against "inter-mediate"; pages 9, 12, 13, 27).
- Sans-serif and monospace text is Computer Modern in pdfLaTeX and Latin Modern in Tectonic. The two look almost the same.
- The log has two warnings the Tectonic log does not have: a font substitution for a backslash in monospace text (page 26), and a note from the `caption` package that it does not know the class.

I did not find a defect in the pdfLaTeX layout, but I have not checked it page by page the way the layout rounds checked the Tectonic PDF. Sample renders are in `png\` (`pdflatex_p06.png`, `tectonic_p06.png`, `pdflatex_p45.png`).

| | Tectonic PDF | pdfLaTeX PDF (after Step 2) |
|---|---|---|
| Layout verified in the layout rounds | yes | no |
| Class a (Greek with Latin) | 69 | 69 |
| Class c (unmapped operators) | 26 | 3, in Fig. 4 only |
| Class d (ligature) | 8 | 0 |
| Split accents in reference names | 0 | 8 |

Saved copies: `main_ijprai_rewritten_tectonic_2026-11-11build.pdf`, `main_ijprai_rewritten_pdflatex_2026-11-13.pdf` (before the fix), `main_ijprai_rewritten_pdflatex_after_step2_2026-11-13.pdf` (final).

If the journal compiles your LaTeX source itself, its build will be a pdfLaTeX build and the right-hand column is the relevant one.

## 5. Decisions for you (nothing applied)

**D1. Accented reference names in the pdfLaTeX build.** Adding `\usepackage[T1]{fontenc}` inside the `\ifPDFTeX` block makes the four names extract correctly (tested: 8 precomposed letters, 0 split accents) and restores the underscores. **Visible effect:** it changes line breaks. Against the current pdfLaTeX PDF, 27 of 48 pages differ in rendering. Page count, numbering and the page of every label stay the same. The Tectonic PDF is not affected. I recommend it only if the pdfLaTeX PDF is the one you will submit, and then the layout should be looked over once.

**D2. The three `\widetilde` accents in Fig. 4a and 4b.** They are unmapped in both builds. Mapping them means rebuilding those two figure PDFs with pdfLaTeX, which may shift text inside the figures slightly and would need the same before/after comparison as the Flag 1 marker fix. Fig. 4 is not a protected figure. The alternative is to leave them: 3 glyphs on one page.

**D3. The operating threshold is written two ways.** `\gamma_{\mathrm{conf}}^*` in the text and the Table 12 note, `\gamma^*` in the captions of Fig. 10 (`04_proposed_methodology.tex:321`) and Fig. 17 (`10_deployment_considerations.tex:45`). **Visible effect of aligning them:** the two captions would read `(γ*conf = 0.60)` in place of `(γ* = 0.60)`. No protected content is involved.

**Standing from your earlier decisions, unchanged:** the Tectonic PDF keeps classes c and d, because there is no Tectonic equivalent of the mapping, and you ruled out editing the finished PDF and switching off the `ffi` ligature.

## 6. Tools and raw output

- `layout_tools/mathflag_pdflatex_variants.py`: builds the pdfLaTeX variants in `working\pdflatex_variants\` from a copy of the manuscript.
- `layout_tools/mathflag_counts.py`: the counts in section 3 (`extract/step2_counts.txt`).
- `layout_tools/mathflag_compare_variants.py`, `mathflag_compare_aux.py`: page rendering, word sequence and label comparison.
- `extract_pdflatex/` (before), `extract_pdflatex_after/` (final), `extract_pdflatex_noblock/`: full token tables for the pdfLaTeX builds, same format as `extract/`.
