# Round 19, item 1: typewriter font fix (DRAFT 2026-11-16)

Approved by the author ("Approve font fix").

## Change

New copy `manuscript_r19_DRAFT\` (copied from `manuscript_r17_DRAFT\`, which is unchanged; `manuscript\` untouched).
One source change, copy commit 95c8d77 (before: d2ab51f), in `main_ijprai_rewritten.tex` after line 90:

```latex
\renewcommand{\rmdefault}{lmr}
% Typewriter font: without this, pdfLaTeX sets \texttt in bitmap (Type 3) EC fonts under T1.
\renewcommand{\ttdefault}{lmtt}
```

Nothing else changed: no table, caption, sentence, figure or value.

## Checks (`layout_tools\r19_font_build.py`, output `BUILD_CHECKS_DRAFT.txt`)

| Check | Result |
|---|---|
| pdfLaTeX build | exit 0, 48 pages, 0 errors, 0 undefined refs, 0 font warnings |
| Tectonic build | exit 0, 48 pages, 0 errors, 0 undefined refs, 0 font warnings |
| Type 3 fonts, before (`Journal_Final_Version_paper.pdf`) | 2: F83 (pp. 14, 15, 44), F82 (p. 15) |
| **Type 3 fonts, after, pdfLaTeX** | **none** (typewriter now LMMono8-Regular, LMMono10-Regular, Type 1) |
| Type 3 fonts, after, Tectonic | none |
| Extracted text vs current paper PDF | identical, all 48 pages |
| Layout | words moved only on pp. 14, 15, 44, only on the lines containing `\texttt`, by at most 0.16 pt; no line broke differently, no page reflowed |
| Integrity script | PASS |
| Text-layer scan (white, invisible, transparent, < 3 pt, off page, U+FFFD, private use, control chars, command fragments, new non-ASCII) | 0 everywhere (`textlayer_scan_DRAFT.txt`) |
| Leftovers (C1-C7 labels, `\todo`, `extit`, TODO) | none |

**The Type 3 fonts are gone.**

## Output

`manuscript_r19_DRAFT\main_ijprai_rewritten_pdflatex_r19_DRAFT_2026-11-16.pdf` (pdfLaTeX) and
`manuscript_r19_DRAFT\build_rewritten\main_ijprai_rewritten.pdf` (Tectonic).
`Journal_Final_Version_paper\` is not changed.
