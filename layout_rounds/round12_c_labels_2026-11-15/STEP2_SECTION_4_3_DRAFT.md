# Step 2: Section 4.3 rewritten (draft for approval, nothing applied)

Date: 2026-11-15. Old text: `sections_rewritten/04_proposed_methodology.tex`, lines 49-64 (copy in `section_4_3_old.tex`). New text: `section_4_3_new_DRAFT.tex`. The manuscript has not been edited.

## Result in brief

| | Old | New |
|---|---|---|
| Heading | Architectural Alignment and Change Mapping | **Differences from the Baseline** |
| Label key | `subsec:change_mapping` | `subsec:change_mapping` (unchanged) |
| Form | one paragraph, a list of seven items with C-labels and bold run-in titles, one closing paragraph | five paragraphs of prose, no list, no bold, no C-label |
| Words | 402 | 422 |
| Sentences | 29 (seven of them are the bold item titles) | 27 |
| Longest sentence | 29 words | 24 words |
| Sentences over 35 words | 0 | 0 |
| Math expressions | 10 | the same 10, character for character |
| Number tokens | 24 | 22 (the two missing are `1-Stage` in a bold item title; see point 2 below) |

## 1. Old and new, side by side

Grouped as you asked: network design, loss terms, training and data procedure. The old list items are matched to the new sentences that carry them.

| Old | New |
|---|---|
| **Heading:** Architectural Alignment and Change Mapping | **Heading:** Differences from the Baseline |
| Fig. 3 maps each baseline block (top row) to its counterpart in our adaptation (bottom row). Each vertical connector is one modification, labeled C1 through C7, so the figure shows which components are kept, which are modified, and which loss terms and augmentations are new. | Fig. 3 places each baseline block (top row) above its counterpart in our adaptation (bottom row). A vertical connector joins each pair, so the figure shows which components are modified and which loss terms and augmentations are new. |
| The seven changes in Fig. 3 are: | The seven differences fall into three groups: the network design, the loss terms, and the training and data procedure. |
| | **Paragraph 2: network design** |
| | The network design differs in three places. |
| **C1 Backbone Architecture (Single to Dual-Branch):** The baseline uses a single ResNet-50-FPN network. We use a frozen teacher ResNet-50-FPN and a trainable student ResNet-50-FPN v2, so that base features are retained while the student adapts to novel defects. | The baseline uses a single ResNet-50-FPN network. We use two branches instead: a frozen teacher ResNet-50-FPN and a trainable student ResNet-50-FPN v2. This is intended to retain base features while the student adapts to novel defects. |
| **C2 Target Taxonomy (Generic to Bottle Defects):** The baseline uses generic benchmark classes. We split the label space into base packaging components (\|C_base\| = 3) and novel defect categories (\|C_novel\| = 2). | The baseline also uses generic benchmark classes, whereas we split the label space into base packaging components (\|C_base\| = 3) and novel defect categories (\|C_novel\| = 2). |
| **C3 RoI Predictor Heads (Shared to Decoupled):** The baseline uses a shared 2-FC head for both tasks. We split it into a TwoMLP classification head with CosineLinear normalization and a four-layer convolutional regression head with batch normalization (Conv-4 BN). | For the RoI predictor, the baseline uses one shared 2-FC head for both tasks. We split it into a TwoMLP classification head with CosineLinear normalization and a four-layer convolutional regression head with batch normalization (Conv-4 BN). |
| | **Paragraph 3: loss terms** |
| | We also add two loss terms. |
| **C4 Metric Learning Branch (Added Triplet Loss):** The baseline relies strictly on cross-entropy classification without metric constraints. In our adaptation, we integrate an online semi-hard cosine triplet metric loss (m = 0.3, λt = 0.5) to enforce margin separation between visually confusable defect states. | The baseline trains its classifier with cross-entropy alone, without metric constraints. We add an online semi-hard cosine triplet metric loss (m = 0.3, λt = 0.5), which is intended to enforce margin separation between visually confusable defect states. |
| **C5 Intermediate Distillation (Added Hint Loss):** The baseline has no distillation. We add base-gated feature hint distillation (λd = 10.0) with the squared Frobenius norm across FPN pyramid levels to anchor base representations during adaptation. | The baseline has no distillation. We add base-gated feature hint distillation (λd = 10.0) with the squared Frobenius norm across FPN pyramid levels, intended to anchor base representations during adaptation. |
| | **Paragraph 4: training and data procedure** |
| | The training and data procedure changes in two ways. |
| **C6 Training Schedule (1-Stage to Staged AdamW):** The baseline uses standard SGD with frozen-backbone fine-tuning. We use a staged AdamW schedule with automatic mixed precision and a fractional 0.1× backbone learning rate multiplier. | The baseline trains in a single stage, using standard stochastic gradient descent (SGD) with frozen-backbone fine-tuning. We use a staged AdamW schedule with automatic mixed precision and a fractional 0.1× backbone learning rate multiplier. |
| **C7 Sample Synthesis (Added Zero-Padded Placement):** The baseline uses standard spatial augmentations. We add an instance-level sample synthesis pipeline (p_syn = 0.5) that blends defect crops onto zero-padded canvases with rejection sampling (IoU = 0). | The baseline uses standard spatial augmentations. We add an instance-level sample synthesis pipeline (p_syn = 0.5) that blends defect crops onto zero-padded canvases with rejection sampling (IoU = 0). |
| | **Paragraph 5: why** |
| These changes follow from the defects found on bottling lines, which are visually subtle yet spatially critical. | These changes follow from the defects found on bottling lines, which are visually subtle but spatially critical. |
| Container crushing alters global geometry across hundreds of pixels, whereas a missing closure thread occupies a median bounding box of 117.0 × 50.0 pixels, with 22.8% under 32 pixels (Table 3). | Container crushing alters global geometry across hundreds of pixels. A missing closure thread, by contrast, occupies a median bounding box of 117.0 × 50.0 pixels, with 22.8% under 32 pixels (Table 3). |
| This is a possible reason that single-stage fine-tuning and shared heads are insufficient here. | This is a possible reason that single-stage fine-tuning and shared heads are insufficient here. *(unchanged)* |
| By decoupling heads (C3) and introducing metric clustering (C4), the network acquires the requisite sensitivity to resolve fine-grained anomalies without destabilizing shared representations. | Decoupling the heads and adding metric clustering are intended to give the network the sensitivity needed to resolve fine-grained anomalies without destabilizing shared representations. |
| Concurrently, base-gated hint distillation (C5) and staged optimization (C6) prevent catastrophic degradation of base-class packaging accuracy, ensuring that false rejection of compliant containers remains strictly controlled. | Base-gated hint distillation and staged optimization are intended to limit the degradation of base-class packaging accuracy and, with it, false rejections of compliant containers. |
| | Several of these changes are compared in the progressive ablation of Section 8. |

## 2. The new LaTeX, as it would go into the file

```latex
\subsection{Differences from the Baseline}
\label{subsec:change_mapping}
Fig.~\ref{fig:change_map} places each baseline block (top row) above its counterpart in our adaptation (bottom row). A vertical connector joins each pair, so the figure shows which components are modified and which loss terms and augmentations are new. The seven differences fall into three groups: the network design, the loss terms, and the training and data procedure.

The network design differs in three places. The baseline uses a single ResNet-50-FPN network. We use two branches instead: a frozen teacher ResNet-50-FPN and a trainable student ResNet-50-FPN~v2. This is intended to retain base features while the student adapts to novel defects. The baseline also uses generic benchmark classes, whereas we split the label space into base packaging components ($|\mathcal{C}_{\mathrm{base}}|=3$) and novel defect categories ($|\mathcal{C}_{\mathrm{novel}}|=2$). For the RoI predictor, the baseline uses one shared 2-FC head for both tasks. We split it into a TwoMLP classification head with CosineLinear normalization and a four-layer convolutional regression head with batch normalization (Conv-4 BN).

We also add two loss terms. The baseline trains its classifier with cross-entropy alone, without metric constraints. We add an online semi-hard cosine triplet metric loss ($m=0.3$, $\lambda_t = 0.5$), which is intended to enforce margin separation between visually confusable defect states. The baseline has no distillation. We add base-gated feature hint distillation ($\lambda_d = 10.0$) with the squared Frobenius norm across FPN pyramid levels, intended to anchor base representations during adaptation.

The training and data procedure changes in two ways. The baseline trains in a single stage, using standard stochastic gradient descent (SGD) with frozen-backbone fine-tuning. We use a staged AdamW schedule with automatic mixed precision and a fractional $0.1\times$ backbone learning rate multiplier. The baseline uses standard spatial augmentations. We add an instance-level sample synthesis pipeline ($p_{\mathrm{syn}} = 0.5$) that blends defect crops onto zero-padded canvases with rejection sampling ($\mathrm{IoU} = 0$).

These changes follow from the defects found on bottling lines, which are visually subtle but spatially critical. Container crushing alters global geometry across hundreds of pixels. A missing closure thread, by contrast, occupies a median bounding box of $117.0 \times 50.0$ pixels, with $22.8\%$ under 32 pixels (Table~\ref{tab:box_scale_stats}). This is a possible reason that single-stage fine-tuning and shared heads are insufficient here. Decoupling the heads and adding metric clustering are intended to give the network the sensitivity needed to resolve fine-grained anomalies without destabilizing shared representations. Base-gated hint distillation and staged optimization are intended to limit the degradation of base-class packaging accuracy and, with it, false rejections of compliant containers. Several of these changes are compared in the progressive ablation of Section~\ref{sec:ablation_study}.
```

It replaces source lines 49 to 64 (the heading up to the end of the closing paragraph). Line 65, the blank line before `\subsection{Instance-Level Sample Synthesis}`, stays.

## 3. Every number and symbol, old against new

From `rewrite_check.txt` (`layout_tools/rewrite_check.py`).

### Math expressions (whitespace ignored)

| Expression | Old | New |
|---|---|---|
| `$\|\mathcal{C}_{\mathrm{base}}\|=3$` | 1 | 1 |
| `$\|\mathcal{C}_{\mathrm{novel}}\|=2$` | 1 | 1 |
| `$m=0.3$` | 1 | 1 |
| `$\lambda_t = 0.5$` | 1 | 1 |
| `$\lambda_d = 10.0$` | 1 | 1 |
| `$0.1\times$` | 1 | 1 |
| `$p_{\mathrm{syn}} = 0.5$` | 1 | 1 |
| `$\mathrm{IoU} = 0$` | 1 | 1 |
| `$117.0 \times 50.0$` | 1 | 1 |
| `$22.8\%$` | 1 | 1 |
| **All** | **10** | **10, identical** |

### Numbers outside math

| Number | Where | Old | New |
|---|---|---|---|
| 32 | "under 32 pixels" | 1 | 1 |
| 50 | ResNet-50-FPN | 3 | 3 |
| 2 | 2-FC | 1 | 1 |
| 4 | Conv-4 | 1 | 1 |
| 1 | **1-Stage**, in the bold item title of C6 | 1 | **0**. Now the words "in a single stage" |
| C1 to C7 | item labels and in-text labels | 11 occurrences, 13 label tokens | 0 |

### References

| | Old | New |
|---|---|---|
| `\label{subsec:change_mapping}` | 1 | 1 |
| `\ref{fig:change_map}` | 2 | 1 |
| `\ref{tab:box_scale_stats}` | 1 | 1 |
| `\ref{sec:ablation_study}` | 0 | **1** (new pointer to Section 8, as you asked) |

## 4. Did any claim change strength?

| Old claim | New | Strength |
|---|---|---|
| teacher and student "so that base features are retained" | "intended to retain base features" | weaker |
| triplet loss "to enforce margin separation" | "intended to enforce margin separation" | weaker |
| hint distillation "to anchor base representations" | "intended to anchor base representations" | weaker |
| the baseline "relies strictly on cross-entropy classification" | "with cross-entropy alone" | same |
| "the network acquires the requisite sensitivity" | "are intended to give the network the sensitivity needed" | weaker |
| distillation and staged optimization "prevent catastrophic degradation ... ensuring that false rejection ... remains strictly controlled" | "are intended to limit the degradation ... and, with it, false rejections" | weaker. No claim that forgetting is prevented or that false rejection is controlled |
| "a possible reason that single-stage fine-tuning and shared heads are insufficient" | unchanged | same |
| (none) | "Several of these changes are compared in the progressive ablation of Section 8." | new pointer. "Several", not "each": the ablation does not isolate the head decoupling (Section 4.5 says so), the label split or the teacher branch on its own |

No new number, result, reason or citation was added.

## 5. Style checks on the new text

| Check | Result |
|---|---|
| Em dashes | 0 |
| Bold run-in labels, list environments | 0 |
| C-labels | 0 |
| "requisite", "acquires", "strictly", "ensuring", "prevent", "catastrophic", "Concurrently", "Furthermore", "Moreover", "Crucially" | 0 (the old text had 8) |
| Sentences over 35 words | 0. Lengths run from 5 to 24 words, mean 15 |
| `\ref` without `~` | 0 |
| Integers up to ten written as digits in prose | 0. "2-FC" and "Conv-4" are component names, kept as written |
| Abbreviations | SGD is now spelled out at first use. AdamW, TwoMLP, CosineLinear, FPN, RoI and Conv-4 BN are as in the old text |
| "Fig." and "Table" | as elsewhere in the paper |

## 6. Points for your decision

1. **"which are kept" was dropped** from the first paragraph. All seven columns of Fig. 3 have a connector, so the figure shows no component kept unchanged; the shared modules (RPN, RoI) are not in Fig. 3. If you want the phrase back, the sentence becomes "...so the figure shows which components are kept, which are modified, and which loss terms and augmentations are new."
2. **"1-Stage"** was part of the bold item title. It now reads "The baseline trains in a single stage". This keeps the information, but the token `1` disappears. In Step 5 it will be listed with the C-labels as an expected difference.
3. **Four short sentences organize the groups**: "The seven differences fall into three groups...", "The network design differs in three places.", "We also add two loss terms.", "The training and data procedure changes in two ways." They add no fact. The counts match the list: 3 + 2 + 2 = 7.
4. **"spatially critical"** is kept from the old text. It is vague. Cutting it would leave "which are visually subtle". Your call.
5. **Terms kept as in the source**, as you asked: "online semi-hard cosine triplet metric loss", "metric clustering", "a missing closure thread". The open questions on the triplet naming and on the no-cap description stay logged in `AUTHOR_QUESTIONS.md`.
6. **Length.** The new text is 20 words longer. That is mainly the four organizing sentences and the "intended to" wording. On the page this should be about the same height, because the list took one line per item title.

**Stopped here. Nothing was applied. Waiting for your approval of the new text, or your changes to it.**
