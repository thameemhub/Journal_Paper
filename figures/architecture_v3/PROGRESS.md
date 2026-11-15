# Progress, architecture_v3 (DRAFT, 2026-11-15)

Resume with /fig:resume-project and /fig:status (memory: figure-memory/ in this folder).

## Stage A: state check
- manuscript\ (original, HEAD 6670b5e): Figs. 1-11, 17 redrawn in round 13 with figjournal.tex (16 sources). Untouched since.
- manuscript_r14_DRAFT\: round 13 figures + Fig. 2 replaced by arch_overview; approved F4, F5, F6, F8, F11 applied (user "approve", round 14); humanizer on 7 sentences.
- manuscript_r15_DRAFT\ (latest, HEAD d9a591f): r14 + all 16 sources restyled with architecture_v2/figref.tex (style only, word lists identical).
- So all in-scope figures were replaced in r14/r15; v3 starts from manuscript_r15_DRAFT.
- Note: F4, F5, F6, F8, F11 were already applied in r14 at the user's approval. v3 keeps them as they are (no revert, no further change). F1 open, untouched.
- No reference image at figures\reference\style_ref.png: the written spec (section 2.1-2.2 of the task) is used.
- /fig:status: memory initialised (figure-memory/), dashboard status_stageA_DRAFT.json (no prior runs).
- Stage B: PLAN.md, STYLE_SPEC.md, PROVENANCE.md, figref.tex (+ figref_v3.tex loader). Environment probed read-only; TikZ stack.
- Stage C: Fig. 2 pilot redrawn (role styles); 1 refinement (FPN slabs moved behind-right so input arrows stay clear); QC PASS (7.07 bp text, 0.498 bp lines, words identical, text layer clean); before_after/fig2_*.png.
- Stage D: Fig. 2 integrated in manuscript_r15_DRAFT; Tectonic + pdfLaTeX 48 pp, labels unchanged, integrity PASS, text layer clean, no leftovers; Overleaf r15 rebuilt.
- Stage E: all 15 remaining sources role-styled (r15v3_restyle.py ROLE map); refinement 1 = backbone trapezoid redrawn as path picture (normal height, clear arrows); QC PASS for all 16 (words identical, text >= 7.07 bp, lines >= 0.498 bp, text layer clean). Integrated in one batch (Fig. 2 re-integrated with the refined trapezoid).
- Stage E integrated: Tectonic + pdfLaTeX 48 pp, labels unchanged, integrity PASS, text layer clean, no leftovers; Overleaf r15 rebuilt. Overview: before_after_overview/BEFORE_AFTER_REPORT_DRAFT.png (round 14 vs v3). Stage F written in QC_REPORT.md.
- r15 decisions: Fig. 7a and Fig. 10 layout fixes integrated; checks PASS; Overleaf r15 rebuilt. Item 2 (reverts) and item 3 (provenance) blanks left unfilled: no revert, PROVENANCE.md unchanged.
