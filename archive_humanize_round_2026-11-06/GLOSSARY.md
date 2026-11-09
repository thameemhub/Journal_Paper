# Manuscript Glossary & Canonical Terminology

This glossary defines the authoritative technical vocabulary and canonical forms to be enforced across all sections of `main_ijprai_humanized.tex`.

| Term / Concept | Canonical Form | Deprecated / Disallowed Variants | Rationale / Usage Rule |
|---|---|---|---|
| **Learning Paradigm** | `few-shot` | `few shot`, `low-shot` | Always hyphenated as a compound modifier. |
| **Missing Cap Defect** | `\textit{no-cap}` | `no-cap`, `no cap`, `No-Cap` | Italicized as a dataset class identifier. |
| **Crushed Bottle Defect** | `\textit{crumbled}` | `crumbled`, `crumbled container` | Italicized as a dataset class identifier. |
| **Compliant Bottle** | `compliant container`, `\textit{not-crumbled}` | `pristine`, `clean bottle` | Replaces promotional/marketing "pristine" with neutral industrial terminology. |
| **Closure Cap** | `\textit{cap}` | `cap` (when referring to class) | Italicized when designating the semantic class label. |
| **Container Label** | `\textit{label}` | `label` (when referring to class) | Italicized when designating the semantic class label. |
| **Model Architecture** | `Extreme R-CNN` | `adapted Extreme R-CNN`, `our framework` | Capitalized proper noun for the model framework. |
| **Baseline Model** | `TFA baseline` | `TFA`, `two-stage fine-tuning` | Two-Stage Fine-Tuning Approach (Wang et al., 2020). |
| **Backbone Network** | `ResNet-50-FPN~v2` | `ResNet-50-FPN v2`, `ResNet-50-FPN` | Always with non-breaking space before `v2`. |
| **Teacher Guidance** | `hint distillation` | `feature hint distillation`, `base-gated hint distillation` | Use `hint distillation` generally; `base-gated hint distillation` when discussing gating specifically. |
| **Metric Loss** | `Siamese cosine triplet loss` | `triplet loss`, `cosine triplet loss` | Use full name on first introduction; `triplet loss` in subsequent technical text. |
| **Metric: Novel Detection** | $n\mathrm{AP}_{50}$ | `nAP50`, `nAP_50` | Mathematical notation for mean Average Precision on novel classes at IoU 0.50. |
| **Metric: Base Retention** | $b\mathrm{AP}_{50}$ | `bAP50`, `bAP_50` | Mathematical notation for mean Average Precision on base classes at IoU 0.50. |
| **Metric: Defect Escape Rate** | $\mathrm{FNR}_{\mathrm{def}}$ | `FNR_defects`, `FNR`, `defect escape rate` | In math/tables use $\mathrm{FNR}_{\mathrm{def}}$; in prose use "defect escape rate" or "defect false negative rate ($\mathrm{FNR}_{\mathrm{def}}$)". |
| **Spelling Convention** | American English | British English (`formalised`, `licence`) | Standardize on American spelling: `formalized`, `license`, `color`, etc. |

