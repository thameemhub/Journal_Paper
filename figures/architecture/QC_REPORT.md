# QC report: arch_overview (fig:audit, draft of 2026-11-15)

**Result: PASS.** Two render rounds. Round 1: the Input Image to Sample Synthesis arrow had almost no shaft. Fixed by shrinking the thumbnail to 9 mm and moving Sample Synthesis 1 mm right. Round 2: no CRITICAL or MAJOR findings.

Every element is traced to the paper. "Sec. 4.2" is `04_proposed_methodology.tex` line 36; "Cap." is the Fig. 2 caption, line 32; "Fig. 2" is the paper's current Fig. 2 (identical content, checked by `content_check_DRAFT.txt`).

| Element in the figure | Source in the paper |
|---|---|
| Input Image (photo thumbnail with red defect box) | Fig. 2 |
| Sample Synthesis | Sec. 4.2: "Training images containing defects ... first pass through **Sample Synthesis**"; Cap.: "Synthesized training samples" |
| Teacher Backbone, Teacher FPN (frozen, double outline) | Sec. 4.2: "the frozen **Teacher Backbone** ... and their FPNs" |
| Student Backbone, Student FPN (trainable) | Sec. 4.2: "the trainable **Student Backbone** and their FPNs"; Cap.: "dual-stream Teacher and Student networks" |
| Hint Loss, dashed from Teacher FPN and Student FPN | Sec. 4.2: "A **Hint Loss** ... penalizes differences between their pyramid features"; Cap.: "masked hint loss" |
| RPN Module, then RoI | Sec. 4.2: "Proposals from the student **RPN Module** are pooled by **RoI**" |
| Student FPN to RoI (bypass, data flow) | Fig. 2 (RoI pooling reads FPN features) |
| RoI fork to FC Head and Conv Head | Sec. 4.2: "these regional features diverge into isolated **Decoupled Heads**" |
| FC Head to *p_i(c)* | Sec. 4.2: "the **FC Head** computes ... scores *p_i(c)*" |
| FC Head to Triplet Loss (dashed) | Sec. 4.2: "and supervises the semi-hard **Triplet Loss**"; Cap.: "regularized by Siamese cosine triplet loss" |
| Conv Head to *b_i* | Sec. 4.2: "the **Conv Head** predicts bounding-box adjustments *b_i*" |
| Containers: Teacher Stream, Student Stream, Decoupled Heads | Fig. 2 |
| Legend: Frozen, Trainable, Data Flow, Loss / Distill, Defect Box | each item is drawn (Defect Box = the red box in the thumbnail) |

**Content against the current Fig. 2:** the same 27 text items, 0 words missing or added. The same 17 arrows (kind, source, target), with identical directions. Nothing invented. Following the PLAN, the figure omits the total-loss weights, the cosine-classifier details and the schedule, as Fig. 2 does; these are drawn in Figs. 5, 8 and 9.

| Check | Result |
|---|---|
| Size | 127.00 x 61.90 mm (text width; same height as the current Fig. 2) |
| Smallest text, scripts included | 7.07 pt (scripts); body text 7.97 pt |
| Thinnest line | 0.5 pt |
| Overlaps, text crossing outlines, clipping | none |
| Arrow directions | all follow the data flow left to right; losses point into the loss boxes |
| Line crossings | none |
| Text layer | real text in LMRoman8 and Computer Modern; 0 white, invisible, transparent or sub-7-pt spans; 0 U+FFFD, private-use, tab or control characters; no non-ASCII characters |
| Grayscale (`arch_overview_grayscale_DRAFT.png`) | frozen = double outline, loss = square corners, loss link = dashed: all visible without colour |
| Suite audit (`audit_render_quality.py` on the 400 dpi PNG) | PASS |
| SVG | 27 `<text>` elements (text kept as text) |

**Minor, accepted:** the label "Input Image" ends 0.7 mm from the left edge (inside the figure, not clipped).
