# Changes in manuscript_r14_DRAFT (draft of 2026-11-15)

| File in the copy | Change |
|---|---|
| `figures/src/fig2_proposed_extreme_rcnn.tex` | replaced by `figures/architecture/arch_overview.tex` (same blocks, arrows and labels; thumbnail path via `\graphicspath`; Input Image arrow lengthened, thumbnail 9 mm, Sample Synthesis and split 1 mm / 0.5 mm right, RPN box 13 mm wide) |
| `figures/fig2_proposed_extreme_rcnn.pdf` | replaced by `arch_overview.pdf` |

Figure label `fig:proposed_architecture` unchanged.

**Captions changed: none.** The new figure has exactly the content of the previous Fig. 2, so no caption became wrong. The open caption items F4, F5 and F8 in `layout_rounds/round13_figures_2026-11-15/FIGURE_FLAGS.md` were not touched.

No other file in the copy was changed. `manuscript\` itself is untouched.

## Humanizer pass (2026-11-15, on your /humanizer request)

The skill scan found 8 sentences with AI-writing tells in the prose, skipping equations, tables, algorithms, the protected result figures and the declarations. Seven were reworded; no number, symbol, citation, label or claim strength changed.

| File | Before | After |
|---|---|---|
| 04 (Sec. 4.4) | Substantial performance gains from synthesis are only unlocked when combined with unfrozen backbone fine-tuning, feature hint distillation, and metric separation. | Synthesis improves performance substantially only when it is combined with unfrozen backbone fine-tuning, feature hint distillation, and metric separation. |
| 04 (Sec. 4.8) | ...a composite multi-task objective that harmonizes proposal generation, ... | ...a composite multi-task objective that combines proposal generation, ... |
| 04 (Sec. 4.8) | Balancing these diverse loss components is essential to ensure that metric clustering and hint distillation cooperate rather than compete with spatial localization. | The loss components have to be balanced so that metric clustering and hint distillation do not compete with spatial localization. |
| 07 (Sec. 7.2) | ...base accuracy ($b$AP50), demonstrating that cosine classification, feature hint distillation, and triplet metric separation effectively break the trade-off between novel plasticity and base retention. | ...base accuracy ($b$AP50). In this setting, cosine classification, feature hint distillation, and triplet metric separation together avoid the trade-off between novel plasticity and base retention. |
| 08 (Sec. 8.2.4) | The addition of Siamese cosine triplet loss yields substantial performance gains. | Adding the Siamese cosine triplet loss gives large gains. |
| 09 (Sec. 9.2.2) | ...the absence of the cap flange, ensuring confident proposals on 14 of 15 instances. | ...the absence of the cap flange, and the model gives confident proposals on 14 of 15 instances. |
| 12 (Conclusion) | ...while Siamese metric learning enhances class separation... | ...while Siamese metric learning improves class separation... |

Left as written:
- **Section 2.1, "substantially outperformed":** this reports a cited result.
- **The new "substantially" in Section 4.4:** it keeps the original strength of the claim.

## Approved items applied (2026-11-15, your "approve")

Applied exactly as proposed in `layout_rounds/round13_figures_2026-11-15/F_ITEMS_FOR_APPROVAL_DRAFT.md`, main variants:

| Item | Where | Change |
|---|---|---|
| F4 | Fig. 1 caption | deleted "Snowflake icons mark modules frozen during Stage~2 adaptation; flame icons mark trainable predictors." |
| F5 | Fig. 8 caption | "..., the student backbone at fractional rate (0.1×), and leave the teacher completely frozen (0×)." → "... and the student backbone at fractional rate (0.1×); the teacher, not shown, stays frozen (0×)." |
| F5 | Fig. 10 caption | "..., confidence threshold calibration (γ*_conf = 0.60), and the proposed inline conveyor deployment with pneumatic fail-safe actuation." → "..., calibration, line deployment and production audit." |
| F8 | Fig. 2 caption | "a TwoMLP classification head" → "an FC classification head (TwoMLP)" |
| F11 | Section 4.9 | the flame icon → "(orange boxes)"; the two snowflake icons → "(double outline)" |
| F6 | Fig. 6(b) | Feature Loss now points into ⊗ (multiplied by the Base Gate), ⊗ into Hint Loss; arrow added from **F**^S − **F**^T into ⊖. Same blocks, labels and numbers; λ_d = 10.0 stays in the Hint Loss box |

**Not applied:** F1 (Fig. 17 speed), because no speed was given.

**Integrity exception added for the copy:** removed number tokens "0.60" (Fig. 10 caption), "2" ("Stage~2" in the deleted Fig. 1 sentence) and "0.08" ×3 (sizes of the removed icon macros).
