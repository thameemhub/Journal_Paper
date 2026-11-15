# Figure flags (content questions; nothing changed)

Round 13, draft of 2026-11-15. Content is frozen, so none of these items will be changed without your decision. They are listed so that the redraw can follow your answer.

| # | Figure | What I found | Why it matters | Options |
|---|---|---|---|---|
| F1 | Fig. 17 | "Conveyor Line 600 BPM (1.2 m/s)" in the figure; the text (Sections 4.10 and 10.1) gives 1.5 m/s and the range 1.5-2.5 m/s | Figure and text disagree (known item T4 in `TABLE_FLAGS.md`) | keep as is / change the figure to 1.5 m/s / change the text |
| F2 | Figs. 4-7 | Each panel has a title inside the graphic that repeats its subcaption (for example "TwoMLP Classification Branch" above subcaption "(a) TwoMLP Classification Branch") | The same words appear twice; journals usually keep only the subcaption | keep / remove the in-graphic titles |
| F3 | Figs. 1, 2, 8, 10, 11, 17 | Legend entries that do not occur in the figure: "Loss Link" and "Defect Box" (Fig. 1); "Defect Box" (Fig. 2); "Frozen", "Trainable", "Pairwise Metric", "Defect Box" (Figs. 8, 11, 17); "Trainable", "Pairwise Metric", "Defect Box" (Fig. 10) | A legend should explain only what is shown | keep / remove the unused entries / one shared legend for the whole paper |
| F4 | Fig. 1 | The caption says "Snowflake icons mark modules frozen during Stage 2 adaptation; flame icons mark trainable predictors". The figure has no snowflake at all, and the legend has only a flame ("Trainable"), which no block carries | Caption and figure disagree | add the icons to the blocks named in the caption / change the caption |
| F5 | Figs. 8, 10 | The caption names elements the figure does not show: Fig. 8, "leave the teacher completely frozen (0×)" (no teacher in the figure); Fig. 10, "confidence threshold calibration (γ*_conf = 0.60)" and "pneumatic fail-safe actuation" (Phase 5 is "Calibration" without the value; no actuation block) | Caption and figure disagree | keep / edit the caption / add the items to the figure |
| F6 | Fig. 6b | **F**^S − **F**^T stands beside the ⊖ circle with no arrow into it; Feature Loss points down into Hint Loss while the gate result ⊗ points up into it, so the order "difference, norm, gate, weight" is not clear | The drawn flow may not match Eq. (15) | keep / ask me to propose a corrected flow for your review |
| F7 | Fig. 11 | "Fixed Seeds" is drawn as a red dashed arrow, the style the legend calls "Loss / Distill" | The arrow style says "loss", but the meaning is "same seeds" | keep / give it its own style and legend entry |
| F8 | Fig. 2 | The caption names "a TwoMLP classification head"; the figure labels the block "FC Head" | Different names for one block | keep / align the label or the caption |
| F9 | Fig. 9 | No block carries a frozen or trainable icon, yet the legend explains both | The legend cannot be matched to the figure | keep / add icons to the blocks / remove those legend entries |
| F10 | Figs. 2, 5 | Arrows of zero length because boxes touch or overlap (Conv Head → *b_i* in Fig. 2; FC1 → FC2 and Conv-4 → Flatten & Linear FC in Fig. 5). Only a head that looks reversed is visible | Not a content change: the source direction is clear, and the redraw will give these arrows length. Listed so you know the arrows exist | none needed |

---

## Status after the redraw (round 13, draft of 2026-11-15)

### Done in this round

| # | Decision | What was done |
|---|---|---|
| F2 | Remove panel titles that repeat the subcaption | Removed in Figs. 5a, 5b, 6a and 7a/7b (the conditions in Fig. 7 kept as labels). **Correction to Step 1:** the titles of Figs. 4a, 4b and 6b do not repeat their subcaptions, so they were kept. See `WORDING_CHANGES.md` |
| F3 | Legends list only what is drawn | Done in Figs. 1, 8, 10, 11, 17. **Correction to Step 1:** "Defect Box" *is* drawn in Figs. 1 and 2, in the photo thumbnail (the red box on the bottle), so it was kept there |
| F7 | "Fixed Seeds" as a neutral note | Grey neutral arrow, italic label |
| F9 | Fig. 9 legend | The legend now explains the double outline (frozen) and the orange fill (trainable), which the blocks do show |
| F10 | Zero-length arrows | Conv Head to *b_i* (Fig. 2), FC1 to FC2 (Fig. 5a), Conv-4 to Flatten & Linear FC (Fig. 5b): now 3 mm or more, same direction |

### Still open (figure and caption left exactly as they were)

| # | Figure | Open item | One-line fix I would suggest (not applied) |
|---|---|---|---|
| F1 | Fig. 17 | The figure says "1.2 m/s"; the text says 1.5 m/s and 1.5-2.5 m/s | change the figure label to "600 BPM (1.5 m/s)", if 1.5 m/s is the measured speed |
| F4 | Fig. 1 | The caption describes snowflake and flame icons; the figure has none | delete the caption's last sentence ("Snowflake icons mark modules frozen during Stage 2 adaptation; flame icons mark trainable predictors.") |
| F5 | Fig. 8 | The caption mentions the teacher (0×), which the figure does not show | "...the student backbone at fractional rate (0.1×); the teacher, not shown, stays frozen (0×)." |
| F5 | Fig. 10 | The caption mentions γ*_conf = 0.60 and pneumatic fail-safe actuation, which the figure does not show | "Panel (b): support acquisition (K = 10), Extreme R-CNN adaptation, calibration, line deployment and production audit." |
| F6 | Fig. 6b | The drawn order (difference, norm, gate, weight) against Eq. (15) | none until you confirm the intended order |
| F8 | Fig. 2 | The caption says "a TwoMLP classification head"; the block is labelled "FC Head" | "...into decoupled heads: an FC classification head (TwoMLP) regularized by..." |

### New, found during the redraw

| # | Where | Item |
|---|---|---|
| F11 | Section 4.9 (`04_proposed_methodology.tex:269`) | The text uses the flame and snowflake icons ("trained (flame)", "frozen teacher (snowflake)", "stays frozen (snowflake)") to point to Fig. 9. The redrawn Fig. 9 legend shows Frozen as a double-outlined box and Trainable as an orange box, so the icons no longer appear in Fig. 9. **Suggested fix (not applied, body text is frozen):** replace the three icons by "(orange)", "(double outline)" and "(double outline)", or by the words "trainable" and "frozen". |
| F12 | Fig. 9 | The Support Set to Student Stream line still crosses the dashed Teacher Stream to Hint Loss arrow once, at a right angle. With the blocks where they are, no route avoids it. Removing it would need a different arrangement of Stage 2, which I did not do because it changes how the figure reads. |
