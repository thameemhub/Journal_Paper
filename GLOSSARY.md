# Glossary (one form per term)

Decisions are applied section by section. "Kept" means the original form was already consistent.

| Concept | Use | Avoid | Notes |
|---|---|---|---|
| few-shot | few-shot | few shot | already consistent |
| Defect-free objects | defect-free (containers); intact (components such as cap or label, where it reads better) | pristine, nominal, structurally sound, undamaged | |
| Class names | \textit{cap}, \textit{label}, \textit{not-crumbled}, \textit{no-cap}, \textit{crumbled} | plain-text not-crumbled | always italic |
| The model | Extreme R-CNN (our adapted model); "the original Extreme R-CNN~\citep{zhang2024extreme}" when the source method is meant | "the architecture", "the framework", "the proposed approach" | "our adaptation" only where the contrast with the original matters |
| Defect FNR (prose) | $\mathrm{FNR}_{\mathrm{defects}}$ | $\mathrm{FNR}_{\mathrm{def}}$, bare FNR | Per the author's decision. Table headers and cells keep $\mathrm{FNR}_{\mathrm{def}}$ (protected). |
| Novel / base AP | $n\mathrm{AP}_{50}$, $b\mathrm{AP}_{50}$ | "novel mAP50", "novel accuracy", "base accuracy" | |
| Differences in percentages | percentage points (pp) | "%" for differences | |
| Prose values | percent (84.2%) | fractions (0.842) | Tables keep fractions. |
| Hint distillation | first use: base-gated feature hint distillation; afterwards: hint distillation | masked/multi-scale/feature-level variants | Table cells keep "Masked Hint Distillation". |
| Triplet loss | first use: cosine triplet loss with semi-hard negative mining; afterwards: triplet loss | 20 variants | Author decision Q4. Siamese only when describing the original paper (01:L15, 02:L14). **Frozen by author decision (OT1): naming left as written.** |
| Synthesis canvas | zero-padded canvas | neutral/black canvas | |
| Teacher / student | teacher, student (lowercase in prose) | Teacher, Student | |
| Seeds | Seed~0, Seed~1, Seed~2 | Seed 0 | |
| Figure reference | Fig.~\ref{} mid-sentence; Figure~\ref{} at the start of a sentence | | |
| Abbreviations defined | FSOD (Sec. 1), FPN (Sec. 1), RPN (Sec. 1, L10), TFA (Sec. 1), mAP (Sec. 1, L23) | redefinitions in later sections | |
| Loss weights | lambda_d, lambda_t | lambda_hint, lambda_tri | Applied: 01:L20, 04:L258, 06:L28 (Q7) |
| Abbreviations defined (final) | BPM (04:L315), LED (10:L8), PLC (10:L36), TTA (06:L36), ReLU (04:L117), NMS (02:L30), RoI (02:L12) | redefinitions of FPN/RPN/TFA/FSOD | |
| Terminology residue (final scan) | 0 hits for "Seed N" without tilde, prose FNR_def, British spelling, em dashes | | The remaining "pristine" (08:L63), "novel mAP" (07:L83), "Figure~\ref" mid-sentence (04:L202) and "illustrates" (04:L220) are all inside frozen triplet sentences (OT1). |
