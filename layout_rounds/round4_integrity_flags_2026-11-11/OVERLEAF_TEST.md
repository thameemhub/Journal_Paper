# Overleaf pdfLaTeX test

Purpose: check the text layer of a pdfLaTeX build, which is the engine the journal is likely to use. pdfLaTeX is not installed on the local machine, so nothing below has been run by me. The `\ifPDFTeX` block in `main_ijprai_rewritten.tex` (lines 3–11) is untested until you do this.

## 1. Upload

Create a new blank Overleaf project and upload these from `C:\Journal_Paper\manuscript\`, keeping the folder structure:

- `main_ijprai_rewritten.tex`
- `ws-ijprai.cls`, `ws-ijprai.bst`
- `references.bib`
- `sections_rewritten\` (13 `.tex` files)
- `figures\`: the `.pdf` and `.png` files that the paper includes, and `figures\src\notation.tex`, `figures\src\tablestyle.tex`, `figures\src\tablestyleA.tex`. The simplest way is to zip the whole `figures` folder without its `old*` and `review` subfolders.
- `main_ijprai_rewritten\` (the three grayscale author photos)

**Photo folder.** The class looks for the author photos in a folder named after the compile job. Overleaf's job name is `output`, not the file name, so the photos will not be found. Do not edit the `.tex`. In Overleaf, create a folder named `output` at the top level and copy the three `author*_gray.png` files into it. I have not confirmed the job name on Overleaf; if the compile still reports a missing `author1_sulthan_1x13_gray.png`, the error message shows the path it wanted.

## 2. Compile

1. Menu → Settings → Compiler: **pdfLaTeX**. TeX Live version: the newest one offered.
2. Menu → Main document: `main_ijprai_rewritten.tex`.
3. Recompile. If references show as `?`, recompile once more.
4. Note the page count (the Tectonic build has 48 pages) and any errors. Open the log (Logs and output files → Other logs → `output.log`) and confirm it contains the lines `cmap.sty` and `glyphtounicode.tex`. If those two are missing, the block did not run.
5. Download the PDF. Save it as `overleaf_pdflatex.pdf` in this round folder.

If the compile fails, send me the first error in the log and stop here.

## 3. Extract the text

In Git Bash, from the round folder:

```
pdftotext -enc UTF-8 overleaf_pdflatex.pdf overleaf_pdflatex.txt
```

## 4. Three checks

**A. The `ffi` words.** Each command should print the count shown. A count of 0 means the word is not extracting as plain letters.

```
grep -c "difficulties" overleaf_pdflatex.txt     # expect 1
grep -c "insufficient" overleaf_pdflatex.txt     # expect 1
grep -c "sufficiently" overleaf_pdflatex.txt     # expect 1
grep -c "coefficient"  overleaf_pdflatex.txt     # expect 1 or more
grep -c "official"     overleaf_pdflatex.txt     # expect 1 or more
grep -c "efficiency"   overleaf_pdflatex.txt     # expect 1 or more
grep -c "affiliated"   overleaf_pdflatex.txt     # expect 1 or 2 (a line break may split one)
grep -c "ﬀ\|ﬁ\|ﬂ\|ﬃ\|ﬄ" overleaf_pdflatex.txt     # expect 0 (no ligature code points left)
```

In the current Tectonic PDF the first seven words fail and the last line reports 8.

**B. The display operators.** Open `overleaf_pdflatex.txt` and look at these places:

| Where | Correct | Wrong (what Tectonic gives now) |
|---|---|---|
| Eq. (5), p. 6, the union over classes | `⋃` or `∪` before `c∈C` | `[` or `�` |
| Eqs. (6) and (7), p. 7, the sums | `∑` | `P` or `�` |
| Fig. 4(b) text and Eq. (11), p. 12–13, the tilde on X and b | `˜` or `~` next to the letter | `e` before the letter, or `�` |
| Eq. (15), p. 17, the tall norm bars | `∥` or `‖` | `�` or nothing |

A quick count: `grep -c "�" overleaf_pdflatex.txt` should print 0.

**C. The marker labels.** These are inside the figure PDFs, which are the same with either engine.

```
grep -c "C1" overleaf_pdflatex.txt     # expect 2 or more (Figs. 2 and 3, plus caption text)
grep -c "Cn" overleaf_pdflatex.txt     # expect 6 (one legend each in Figs. 2, 3, 8, 10, 11, 17)
```

Then open the PDF at page 10 and confirm the markers show dark red letters on a pale red disc with a red ring.

## 5. Also check while you are there

- Reference names: search the `.txt` for `Božič`, `Skočaj`, `Dollár`, `Šela`. If they come out as `Boˇziˇc` or similar, tell me. That would need `\usepackage[T1]{fontenc}` in the pdfLaTeX block, which changes the font encoding, so I did not add it without your approval.
- Page count and any float that moved compared with the Tectonic PDF.

## 6. What to send back

1. Page count and whether the log shows `cmap.sty` and `glyphtounicode.tex`.
2. The output of the commands in 4A and 4C, and what you see at the four places in 4B.
3. The result of the name check in 5.
4. If you upload `overleaf_pdflatex.pdf` to the similarity checker: whether each flag is raised, with pages, count and characters.
