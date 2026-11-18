# Round 24 — External Dataset E (E2) written into the paper (DRAFT, 2026-11-18)

Author's instruction: "yes go with E2 only - write the paper".

## Where
- Paper copy: `C:\Journal_Paper\manuscript_r24_DRAFT\` (copy of `manuscript_r22_DRAFT`, own git).
- PDF: `C:\Journal_Paper\manuscript_r24_DRAFT\main_ijprai_rewritten_pdflatex_r24_DRAFT_2026-11-18.pdf` (50 pages).
- Overleaf folder: `C:\Journal_Paper\overleaf_upload_r24_DRAFT\` (test-compiled alone and with job name `output`: 0 errors, 0 undefined).
- Not touched: `manuscript\`, `manuscript_r22_DRAFT\`, `Journal_Final_Version_paper_r22\`, the frozen E2 files.

## What was applied (script `layout_tools\r24_text.py`, wording from `external_eval_DRAFT\wording_E2_DRAFT\PAPER_WORDING_E2_DRAFT.md`)
| ID | Where | Change |
|---|---|---|
| B1 | Sec. 5 | A–D sentence now also says E gets few-shot adaptation; "All are publicly available … in MS COCO JSON format" narrowed to "External Datasets A–D are …" (E's export format was not part of the check) |
| B2 + A1 | Sec. 5 | "(External Datasets A–D)" added; new paragraph describing External Dataset E and the protocol |
| B3 | Sec. 7 | baselines sentence: V0 (TFA, cosine) also run on E |
| B4 + A2 | Sec. 7 | "few-shot target adaptation was tested only on External Dataset E (below)"; new Table 11 `tab:external_e_fewshot` and the 7-sentence results paragraph |
| B5 | Sec. 11 | fifth limitation rewritten for A–D vs E |
| B6 | Sec. 12 | "baselines on External Datasets A–D were not evaluated" |
| B9 + A3 | Data Availability | "five external corpora (External Datasets A–E)"; attribution sentence for E (option a) |
| A4 | references.bib | `bottle2024defectE` (@misc, Roboflow Universe, CC BY 4.0) |

Decisions taken on the open points (tell me to change any):
- Section 0: CSV-exact wording used ("About three quarters …"; "Neither method learned to detect Dirt reliably … V4 detected at most 2 of them").
- A3: option (a) (project id named in Data Availability).
- B7 (abstract) and B8 (Table 5 row for E): NOT applied. No sentence about E in the abstract or conclusion.
- Layout only: the proposal's table header row lost its `\\` (fixed); column widths 346 → 341 pt so the table fits the 360 pt text width; bib title braces so "Roboflow Universe" keeps its capitals.

## Side effects
- Table numbering: new table is Table 11; old Tables 11, 12, 13 → 12, 13, 14 (all `\ref`; no hard-coded numbers in the text). Contents of Tables 6–13 unchanged (checked).
- Citation numbers: the bib is sorted, the new entry is [2], so every later citation number moves by one (automatic).
- 48 → 50 pages.

## Checks (`layout_tools\r24_build.py` → `BUILD_CHECKS_DRAFT.txt`)
- pdfLaTeX and Tectonic: exit 0, 0 errors, 0 undefined references/citations, 0 font warnings, no Type 3 fonts.
- Integrity (`r24_integrity.py`): r24 = r22 + exactly the logged edits; all existing table environments present verbatim — PASS.
- Text layer: clean for pdfLaTeX; Tectonic shows the same 8 control characters as r22 (pre-existing, Tectonic only).
- Right margin: no word or rule beyond r22's maximum (481.3 bp).
- No C1–C7 / \todo / extit / TODO leftovers.

## Still open (unchanged by this round)
Round 23 new seeds (3–9) not received; Kaggle log for E2 missing; belt speed; Figs 1–2 licence; biographies; Fig 17 latency; ORCID for Lingesh N; base-training epochs; Section 6 settings vs Model.ipynb (MODEL_SPEC flags F1–F13 — Sec. 5 now says E used "the settings used for the primary dataset", which is true for the code).
