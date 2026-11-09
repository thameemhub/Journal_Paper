# Submission status, 2026-11-09 (report only, nothing changed in this round)

**Final build:** Tectonic, exit 0, 0 errors, 0 undefined references or citations, **48 pages**, A4.
- Manuscript commit: `384ff48`. Source: `manuscript/main_ijprai_rewritten.tex`.
- PDF: `manuscript/build_rewritten/main_ijprai_rewritten.pdf`, dated copy in this folder: `main_ijprai_rewritten_2026-11-09.pdf`.
- Integrity vs baseline `9075888`: **PASS** (`integrity_after_final.txt`).
- Diagnostic build: 0 overfull and 0 underfull \hbox.
- Raw evidence: `status_checks_output.txt` (from `layout_tools/status_checks.py`) and `png/final_p01–03, p48`.

## ⚠ Blocker: reported results are not all measured values
- `OUT_OF_SCOPE_NOTES.md` says: "Tables 6–13 and the results text still carry the adjusted ('calibrated') values described earlier. Layout work there waits for the rebuild from raw results."
- `AUDIT.md` (L38, L122, L228–231, L313) and `TODO_EXPERIMENTS.md` (items 1–3) record specific cases:
  - the V0 base AP was "calibrated" from 0.986 to 0.952;
  - Faster R-CNN per-class AP in Table 8 is a "synthetic calibration";
  - the YOLO numbers in Table 6 were "analytically calibrated";
  - the baseline FNRs were never exported from the logs.
- The paper does not disclose any of this. The abstract's headline numbers (nAP50 92.4 % ± 2.4 %, FNR 7.1 % ± 3.6 %, base accuracy 97.1 % ± 1.5 %) come from these tables.

**The paper cannot be submitted** until every reported number is rebuilt from raw results or clearly labelled as not measured. This is the authors' decision and work. It is outside the layout task, and values were frozen throughout.

## Checklist

| # | Item | Status | Evidence |
|---|---|---|---|
| 1 | `\documentclass{ws-ijprai}` with the official class | **DONE** | main L1. `manuscript/ws-ijprai.cls` and `ws-ijprai.bst` are byte-identical (`cmp`) to the copies in `ijprai-2e.zip` (dated 2025-11-27). |
| 2a | Running head | **DONE (format) / NOT DONE (names)** | `\markboth` main L89. Even pages show the page number, then the authors; odd pages show the short title, then the page number. Checked on pp. 2–48 with no mismatch. Italic (`LMRoman8-Italic`). Short title has 6 words (template: ≤ 8). The author string "M. T. S. Mohammed, L. N. and S. V. George" is unconfirmed (L2, item 3 left blank). |
| 2b | Abstract length | **DONE** | 168 words (template: "less than 200 words"). No citations or displayed equations. |
| 2c | Keywords | **DONE** | 5 keywords, semicolon-separated, final period, as in the template sample. |
| 3 | Numbered references in World Scientific style | **DONE, two small defects** | `\bibliographystyle{ws-ijprai}` (official `.bst`), 38 `\bibitem`s, numbered list "1."–"38." on pp. 45–47. Defects: a missing space before "Vol." in refs. 33 and 38 ("…ResearchVol. 119", "…ScienceVol. 13681"), from the protected `.bib` (`OUT_OF_SCOPE_NOTES.md`). Citations used as nouns (`\citet` is let to `\cite`) print as bare superscripts, e.g. "Following ³³, we adopt …" (04 L7). This is wording, not layout, so it is unchanged. |
| 4a | Bold and italic rendering | **DONE** | Group 1 (`4a430a3`): `\rmdefault` = `lmr`. The PDF embeds LMRoman10 Regular, Bold, Italic and BoldItalic. Computer Modern faces in the PDF are math fonts only (CMMI/CMSY/CMEX/CMR in math), which is normal without `unicode-math`. |
| 4b | Paper size | **DONE** | 210.0 × 297.0 mm (A4), matching the template PDF. |
| 4c | Draft stamp removed | **DONE** | `\def\wsdraftnote{}` (main L80–82). No stamp text in any header (status_checks). |
| 5a | Tables 1–5 layout fixed | **DONE** | Group 2 (`8987883`–`e39690c`), `round2_tables_2026-11-09/`. Cells are identical except the approved "Licence" → "License". |
| 5b | Tables 6–13 layout | **NOT DONE (frozen, open)** | Byte-identical in source by design. Open layout notes (`OUT_OF_SCOPE_NOTES.md`): ± and std at about 5 pt (`\scriptscriptstyle`); notes at full width instead of table width; Table 13 `\tabcolsep` 6 pt. They wait for the rebuild from raw results (see Blocker). |
| 6 | Diagrams legible, no clipped labels | **DONE** | Group 3 (`849a586`, `61a440d`). Figs. 1–11 and 17 print all regular text at ≥ 7.04 pt (subscripts smaller); no clipped labels or overlaps on visual check. Result figures 12–16 untouched (frozen). One known content mismatch: Fig. 17 shows 1.2 m/s, the text says 1.5 m/s (T4). |
| 7 | Headers, footers, page numbers | **DONE** | p. 1: `plain` style, catchline block, folio "1" centred at the foot. pp. 2–48: running heads with page numbers, continuous 1–48 (status_checks: no mismatch). |
| 8a | Biography with the three photos at the end | **DONE (layout)** | Group 5 (`384ff48`): class `\biophoto`, grayscale photos 1.0 × 1.3 in (DeviceGray), all three on p. 48, none split. The heading and intro sit at the foot of p. 47. Two wrapped lines in the left-hand sketches run 7.2 pt into the gutter (needs a `\break` in the text; not done). |
| 8b | Biography claims verified | **NOT DONE** | `round5_biography_2026-11-09/BIO_VERIFY.md`: 25 claims; 7 match the title page or ORCID section, 3 are interests, 15 have no supporting file in the project. Waiting for each author's confirmation. |
| 9 | Page count against the template's guidance | **UNKNOWN** | The template (`ws-ijprai.tex`) gives a text area (L70) but no page limit. No IJPRAI page limit is recorded in the project. Current length: 48 pages (45 pages before the references, plus 3 pages of references and biography). Check the journal's author guidelines. |
| 10 | `\todo` markers remaining in the PDF | **NOT DONE: 1 visible** | p. 26, §6 (06 L8): the literal text "\todo{RERUN: ImageNet-only pre-training}" prints, set in `\texttt`. This is the open AUTHOR_QUESTIONS Q1 / WRITING_FLAGS U45 / TODO_EXPERIMENTS item 1. The `\todo` macro itself (main L38) is defined but not called anywhere else. |
| 10b | **New defect found in this pass** | **NOT DONE** | p. 26, same paragraph: the PDF prints "**extitbottle** category". In 06 L8 the `\t` of `\textit{bottle}` was saved as a TAB character during the Section 6 rewrite (commit `6ae4b88`). It is the only control-character corruption in the sources (scan of main + 13 sections). Fix: restore `\textit{bottle}`, a one-character source fix with no change to the wording. Not applied, because this round is report-only. |
| 11 | Open flags | **OPEN** | see below |

## Open flags (counts from the files, 2026-11-09)

| File | Open items |
|---|---|
| `TABLE_FLAGS.md` | **T1:** Table 3 Boxes sum 2,378 vs note 2,500. **T3:** Table 5 External D shows 0 base classes, but Table 10 reports bAP50 0.923. **T4:** Fig. 17 shows 1.2 m/s, the text says 1.5 m/s. T2 (License) is resolved. |
| `OUT_OF_SCOPE_NOTES.md` | Tables 6–11 ± size; Tables 6–13 note width; Table 13 `\tabcolsep`; refs. 33/38 "Vol." spacing; Figs. 12–16 not audited; **calibrated values (Blocker)**. |
| `AUTHOR_QUESTIONS.md` | Still open: Q1 (TODO), Q2/V1 and V3 (versions, TensorRT), Q3 (0.57 < 0.60), Q8 (*no-cap* wording), Q9–Q13, OT1/OT2 (triplet naming), C3/C8, U3, U18, U21, U23, U29, U37, U38, U44, U46, U49, U50, U51, **L1** (title length, deferred), **L2** (names). |
| `WRITING_FLAGS.md` | Open: U16b, U18, U21, U23, U29, U37, U38, U39, U40/U40b, U44, U45, U46, U49–U51; fact-check F1 ⚠ (base AP text vs Table 8), F2 ⚠ (External D), F3 ⚠ (base gate), F4, F6, F7, F8, F12, F13; C3, C8 open; C1, C2, C4–C7 applied, author verification pending. |
| other | `DISCLOSURE_PROPOSAL.md`: the AI-use declaration (13_declarations) is unchanged; the proposed wording waits for the authors and the journal's policy. `TODO_EXPERIMENTS.md`: 3 high-priority reruns (ImageNet-only backbone, YOLO K=10, baseline FNR). |

## Summary
- **Layout:** done for everything in scope: class, fonts, A4, stamp, Tables 1–5, diagrams, floats, running heads, folios and biography.
- **Not ready for submission:**
  - (1) the reported results include calibrated values that are not disclosed (Blocker);
  - (2) one visible `\todo` and one "extitbottle" typo on p. 26;
  - (3) author names (L2) and biography claims are unconfirmed;
  - (4) many content flags are open (above).
