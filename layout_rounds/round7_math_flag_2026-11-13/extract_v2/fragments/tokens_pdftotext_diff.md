| Page | Token (pdftotext) | Code points | Class | Line as extracted |
|---|---|---|---|---|
| 7 | `fθ∗` | U+0066 U+03B8 U+2217 | a | `Base classes are included because training on novel instances alone can cause representati` |
| 8 | `cˆi` | U+0063 U+02C6 U+0069 | f | `j∈Iclean 1 [∃ cˆi ∈ Cnovel with score(cˆi) ≥ γconf ] \|Iclean\|` |
| 8 | `score(cˆi)` | U+0073 U+0063 U+006F U+0072 U+0065 U+0028 U+0063 U+02C6 U+0069 U+0029 | f | `j∈Iclean 1 [∃ cˆi ∈ Cnovel with score(cˆi) ≥ γconf ] \|Iclean\|` |
| 8 | `γconf` | U+03B3 U+0063 U+006F U+006E U+0066 | a | `j∈Iclean 1 [∃ cˆi ∈ Cnovel with score(cˆi) ≥ γconf ] \|Iclean\|` |
| 12 | `IoU(˜bi,` | U+0049 U+006F U+0055 U+0028 U+02DC U+0062 U+0069 U+002C | f | `IoU(˜bi, ˜bj) = 0, ∀ j < i` |
| 12 | `˜bj)` | U+02DC U+0062 U+006A U+0029 | f | `IoU(˜bi, ˜bj) = 0, ∀ j < i` |
| 14 | `ℓ2normalized` | U+2113 U+0032 U+006E U+006F U+0072 U+006D U+0061 U+006C U+0069 U+007A U+0065 U+0064 | f | `which gives a compact 1024-dimensional embedding vi. From vi, the vector is ℓ2normalized (` |
| 14 | `(vˆi` | U+0028 U+0076 U+02C6 U+0069 | f | `which gives a compact 1024-dimensional embedding vi. From vi, the vector is ℓ2normalized (` |
| 18 | `∥vˆ∥2` | U+2225 U+0076 U+02C6 U+2225 U+0032 | f | `Unit Hypersphere ∥vˆ∥2 = 1, Margin m = 0.3` |
| 18 | `vˆi` | U+0076 U+02C6 U+0069 | f | `To further enforce discrete class separation between visually adjacent container categorie` |
| 18 | `Dcos(vˆa,` | U+0044 U+0063 U+006F U+0073 U+0028 U+0076 U+02C6 U+0061 U+002C | f | `max (0, Dcos(vˆa, vˆp) − Dcos(vˆa, vˆn) + m)` |
| 18 | `vˆp)` | U+0076 U+02C6 U+0070 U+0029 | f | `max (0, Dcos(vˆa, vˆp) − Dcos(vˆa, vˆn) + m)` |
| 18 | `Dcos(vˆa,` | U+0044 U+0063 U+006F U+0073 U+0028 U+0076 U+02C6 U+0061 U+002C | f | `max (0, Dcos(vˆa, vˆp) − Dcos(vˆa, vˆn) + m)` |
| 18 | `vˆn)` | U+0076 U+02C6 U+006E U+0029 | f | `max (0, Dcos(vˆa, vˆp) − Dcos(vˆa, vˆn) + m)` |
| 18 | `vˆi⊤vˆj` | U+0076 U+02C6 U+0069 U+22A4 U+0076 U+02C6 U+006A | f | `(yp = ya), the algorithm identifies all negative instances n (yn ≠ ya) that satisfy San <` |
| 19 | `∇θ` | U+2207 U+03B8 | G | `∇θ Ltotal` |
| 20 | `coeﬀicient` | U+0063 U+006F U+0065 U+FB00 U+0069 U+0063 U+0069 U+0065 U+006E U+0074 | d | `validation grid search. Setting the hint distillation scaling parameter to λd = 10.0 provi` |
| 21 | `ηbase∇θLFasterRCNN` | U+03B7 U+0062 U+0061 U+0073 U+0065 U+2207 U+03B8 U+004C U+0046 U+0061 U+0073 U+0074 U+0065 U+0072 U+0052 U+0043 U+004E U+004E | a | `3: for epoch = 1 to Ebase do 4: Update θ ← θ − ηbase∇θLFasterRCNN on Dbase (AdamW, RFS t=0` |
| 21 | `θ;` | U+03B8 U+003B | G | `6: Save Teacher: θbase ← θ; freeze all Teacher parameters. 7: Phase 2: Few-Shot Adaptation` |
| 21 | `vˆi` | U+0076 U+02C6 U+0069 | f | `Normalize: vˆi ← vi/∥vi∥2; compute similarity S, Sij = vˆi⊤vˆj.` |
| 21 | `vˆi⊤vˆj.` | U+0076 U+02C6 U+0069 U+22A4 U+0076 U+02C6 U+006A U+002E | f | `Normalize: vˆi ← vi/∥vi∥2; compute similarity S, Sij = vˆi⊤vˆj.` |
| 21 | `θ` | U+03B8 | G | `Compute Ltri (Eq. 17); update: θ ← θ − η∇θLtotal (body lr 0.1×).` |
| 21 | `θ` | U+03B8 | G | `Compute Ltri (Eq. 17); update: θ ← θ − η∇θLtotal (body lr 0.1×).` |
| 21 | `η∇θLtotal` | U+03B7 U+2207 U+03B8 U+004C U+0074 U+006F U+0074 U+0061 U+006C | a | `Compute Ltri (Eq. 17); update: θ ← θ − η∇θLtotal (body lr 0.1×).` |
| 22 | `(γc∗onf` | U+0028 U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `Panel (a) of Fig. 10 covers base pre-training and qualification. Phase 0 takes the base co` |
| 28 | `γc∗onf` | U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `(2) Operational Confidence Selection: On the validation set, we evaluate precision-recall ` |
| 36 | `γconf` | U+03B3 U+0063 U+006F U+006E U+0066 | a | `To study failure modes and confusion between categories, we examine confusion matrices on ` |
| 37 | `γc∗onf` | U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `Note: Discrete confusion tallies and escaped defect counts evaluated on the 25 held-out te` |
| 42 | `γc∗onf` | U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `Operating Gate γc∗onf = 0.60` |
| 42 | `(γc∗onf` | U+0028 U+03B3 U+0063 U+2217 U+006F U+006E U+0066 | a | `• Edge AI Inference & Consensus: Extreme R-CNN Inference runs at 896 × 896 resolution (mea` |
| 48 | `(aﬀiliated` | U+0028 U+0061 U+FB00 U+0069 U+006C U+0069 U+0061 U+0074 U+0065 U+0064 | d | `Mohammed Thameem Sulthan M is pursuing the B.Tech. degree in Artificial Intelligence and D` |
| 48 | `(aﬀiliated` | U+0028 U+0061 U+FB00 U+0069 U+006C U+0069 U+0061 U+0074 U+0065 U+0064 | d | `Lingesh N is pursuing the B.Tech. degree in Artificial Intelligence and Data Science at St` |
