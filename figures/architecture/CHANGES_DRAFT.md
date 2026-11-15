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
