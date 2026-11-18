# Round 25 — Table 10 removed, E2 table in its place (DRAFT, 2026-11-18)

Author: "remove table 10, replace with table 11". Answers to my question: drop External Datasets A–D entirely; call the remaining dataset "the external dataset".

- Copy: `C:\Journal_Paper\manuscript_r25_DRAFT\` (from manuscript_r24_DRAFT). Script: `layout_tools\r25_text.py` (10 edits).
- PDF: `manuscript_r25_DRAFT\main_ijprai_rewritten_pdflatex_r25_DRAFT_2026-11-18.pdf` (49 pages). Overleaf: `overleaf_upload_r25_DRAFT\`.

## Changes
| Where | Change |
|---|---|
| Abstract | A–D zero-shot sentence (mAP@0.5 0.089–0.456) replaced by one E2 sentence (n AP50 0.495 vs 0.353, paired interval [+0.0005, +0.229], Dirt not learned) |
| Sec. 5.6 | renamed "External Dataset"; A–D paragraphs removed; E2 paragraph kept (now "one external dataset"); Table 5 now Primary + External (6 base, 2 novel, 531 images), note rewritten |
| Sec. 7 subsection | renamed "Generalization to an External Dataset"; A–D intro, Table 10 (zero-shot) and its paragraph removed; new 2-sentence intro; E2 table is now **Table 10**, caption "…on the External Dataset…" |
| Sec. 11 | fifth limitation rewritten for the one external dataset |
| Sec. 12 | A–D sentence replaced by the E2 sentence; baselines sentence → "Faster R-CNN and Meta R-CNN baselines on the external dataset" |
| Data Availability | "one external dataset"; "The external dataset is the Roboflow Universe project …" |

Numbering: Tables 11–13 are back to their r22 numbers (ablation 11, confusion 12, speed 13). No E2 number changed.

## Checks (`r25_build.py` → BUILD_CHECKS_DRAFT.txt)
pdfLaTeX/Tectonic exit 0, 0 errors, 0 undefined; no Type 3 fonts; integrity PASS (r25 = r24 + logged edits; all other tables verbatim); margins within r22's maximum; no "Dataset E", "A–D", 0.089/0.456 left in the source; Tectonic's 8 control characters are the same pre-existing ones.

## Note
The zero-shot A–D results (raw files) still exist in the project; they are only out of the paper. `dataset_sources.md` (cited in Data Availability) may still list A–D — not part of the PDF, not changed.
