# Flag 2: decisions applied on 2026-11-15

Follows `round7_math_flag_2026-11-13\STEP2_FIX_REPORT.md`, `NOTATION_OPTIONS.md` and `SUBMISSION_NOTE.md`.

## Your answers

| Decision | Your answer | Status |
|---|---|---|
| PDF to submit | pdfLaTeX PDF | Built and checked: `main_ijprai_rewritten_pdflatex_2026-11-15.pdf` in this folder |
| D1. T1 font encoding in the pdfLaTeX block | Apply | **Applied** |
| D2. Fig. 4a and 4b wide-tilde accents | Rebuild | **Applied** |
| D3. Threshold in the Fig. 10 and Fig. 17 captions | Align | **Applied** |
| Notation | B, rename symbols | **Not applied.** Needs names and permission for Tables 9, 11, 12 (section 5) |

## 1. What changed in the source

| File | Change |
|---|---|
| `sections_rewritten/04_proposed_methodology.tex:321` (Fig. 10 caption) | `($\gamma^* = 0.60$)` to `($\gamma_{\mathrm{conf}}^* = 0.60$)` |
| `sections_rewritten/10_deployment_considerations.tex:45` (Fig. 17 caption) | the same replacement |
| `main_ijprai_rewritten.tex:9` | one line added inside the `\ifPDFTeX` block: `\usepackage[T1]{fontenc}` |
| `figures/fig_supp4a_synth_perturb.pdf`, `figures/fig_supp4b_synth_canvas.pdf` | rebuilt with pdfLaTeX from the unchanged `.tex` sources. Old PDFs kept in `figures/old_pdf_before_2026-11-15_fig4_pdflatex/` |

Nothing else was edited. Manuscript commits: `181e038` (D3), `35daaeb` (D1). Figure PDFs are git-ignored, so D2 is recorded by the tool `layout_tools/rebuild_fig4_pdflatex.py` and the backup folder.

## 2. Text layer of the pdfLaTeX PDF, before and after

Characters, PyMuPDF / pdfminer.six. "Before" is the pdfLaTeX PDF at the end of Step 2. Full table: `counts_pdflatex.txt`.

| Count | Before | After |
|---|---|---|
| Unmapped glyphs (U+FFFD, or a CMEX glyph read as a letter) | 3 / 3 | **0 / 0** |
| Accents split from letters in reference names | 8 / 8 | **0 / 0** |
| Precomposed accented letters (ž, č, Š, á) | 0 / 0 | 8 / 8 |
| Ligature forms, private-use, variation selectors, zero-width characters | 0 | 0 |
| Greek-with-Latin tokens (class a) | 69 / 70 | 69 / 72 |
| Wide-tilde and hat accents from math | 18 / 18 | 21 / 21 |

The underscores in `rpn_cls`, `box_reg`, `eval_every` and `dataset_sources.md` now extract as underscores.

Class a is unchanged in PyMuPDF. pdfminer.six counts two more because the two aligned captions now contain `γ*conf`. This is the visible effect of D3 that you approved.

**The pdfLaTeX PDF now has no replacement character, no unmapped glyph, no ligature form and no invisible character. The Greek symbols with Latin subscripts are the only item left.**

## 3. Fig. 4a and 4b, old against new

From `fig4_rebuild_compare.txt`:

| | Fig. 4a | Fig. 4b |
|---|---|---|
| Glyphs | 90, same | 132, same |
| Fonts and sizes | same | same |
| Largest glyph shift | 0.051 pt | 0.053 pt |
| Largest shape shift | 0.005 pt | 0.005 pt |
| Pixels differing at 300 dpi | 15 of 367,710 | 157 of 367,710 |
| Wide tilde in the text layer | `e` (wrong) to `˜` (U+02DC) | the same |

The page box differs by 0.004 pt, which is a rounding difference between the two engines. The figures are placed at text width, so it has no effect. Renders: `png\p13_fig4_tectonic_before.png`, `png\p13_fig4_pdflatex.png`.

## 4. Layout of the pdfLaTeX PDF, page by page

Compared with the Tectonic PDF that the layout rounds verified (`pdflatex_layout_check.txt`, contact sheets `png\pdflatex_sheet_p*.png`). I looked at all 48 pages.

| Check | Result |
|---|---|
| Pages | 48 in both |
| Label numbers and the page of every label (98 labels) | identical |
| Text area on every page | within 0.9 pt of the Tectonic PDF |
| Images per page and their positions | identical, 0 pt shift |
| Ink outside the right margin | none on any page (measured on the rendered pages) |
| Words in Tables 6, 8 and 11 | within 1 pt of the Tectonic positions |
| Line breaks | differ on 12 pages (6, 7, 8, 9, 12, 13, 17, 18, 20, 27, 45, 48); no page break moves |
| First and last word of every page | identical |

The class sets `\hfuzz=\maxdimen`, so the log never reports an overfull line in either engine. The margin check above was therefore made on the rendered pages, not from the log.

The Tectonic build still passes: 48 pages, 0 undefined references, numbering unchanged, value-integrity script PASS, Tables 6-13 and Figs. 12-16 byte-identical (`integrity_after_D3_fig10.txt`, `integrity_after_D1D2.txt`). Compared with its build before D1 and D2, the Tectonic PDF differs on page 13 only (the rebuilt Fig. 4). D3 changed the two captions, on pages 22 and 42; I did not run a page comparison for that step.

## 5. Notation rename (Option B): what I need before I can start

You chose to rename. I have not started, for two reasons that are yours to settle.

**a. Protected tables.** `λ_d = 10` is a cell of Table 11, `γ*conf` is in the note of Table 12, and `σ`, `µ` are in Table 9. Your rule keeps Tables 6-13 byte-identical. Renaming these four symbols consistently means opening those three tables. Only the symbol would change, no number.

**b. Names.** The letters free in the paper's math are `e g o q G J O Q Z`. All others are already in use. A proposal built only from free letters and plain words:

| Now | Proposed | Meaning |
|---|---|---|
| `λ_d`, `λ_t` | `q_d`, `q_t` | loss weights |
| `θ`, `θ*`, `θ_base` | `Q`, `Q*`, `Q_base` | model weights |
| `η`, `η_head`, `η_body`, `η_base` | `lr`, `lr_head`, `lr_body`, `lr_base` (upright) | learning rates |
| `γ_conf`, `γ*_conf` | `G_conf`, `G*_conf` | confidence threshold |
| `τ` | `J` | IoU threshold |
| `σ` | `sd` (upright) | standard deviation |
| `µ` | `mean` (upright) | mean |
| `β`, `β_EMA` | `e`, `Z_EMA` | noise fraction, EMA decay |
| `α_c` | `g_c` | per-channel gain |
| `ρ_base` | `ret_base` (upright) | retention ratio |

Work involved: 98 uses in 10 section files, 4 figure graphics rebuilt (Fig. 6b, 8, 10, 17) with before/after comparison, and the layout check repeated because formula widths change.

My view has not changed: these Greek letters are the standard symbols of the field and of the paper you adapt, the rename makes the paper harder to compare with that work, and it is not known that the checker counted these tokens. `SUBMISSION_NOTE.md` explains them. But the choice is yours.

## 6. Still open, outside this task

- Results calibration (Tables 6-13 and the results text), recorded in `round6_status_2026-11-09\SUBMISSION_STATUS.md`. The paper cannot be submitted until this is settled.
- The visible `\todo{RERUN: ImageNet-only pre-training}` on page 27 and the `extitbottle` text on page 26.
- Tables 6, 8 and 11: several adjacent cells touch each other (for example the Extreme R-CNN row of Table 6). It is the same in both PDFs. These tables are protected, so I did not touch them.
- The checker's own pages, count and characters have still not been supplied.
- If you compile on Overleaf, upload `cmex-tounicode.tex` and the two rebuilt Fig. 4 PDFs.

## 7. Notation decision, recorded later on 2026-11-15

Asked how far the rename should go, you answered **"Keep the Greek symbols"**. To the second question (which names, if renaming) you selected the proposed names. The two answers point in different directions. I followed the first, because it is the one that decides whether anything is renamed and it changes nothing in the paper. **No symbol was renamed.** If you did mean to rename, say whether the protected Tables 9, 11 and 12 may be opened, and I will apply the names in section 5.

With the Greek symbols kept, the note to use is `SUBMISSION_NOTE_final.md` in this folder.
