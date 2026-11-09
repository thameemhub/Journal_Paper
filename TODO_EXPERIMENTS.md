# Todo Experiments & Verification Register

This register catalogs empirical benchmarks and experiments required to strengthen scientific claims in future revisions of the manuscript, ordered by priority.

---

## High Priority

1. **ImageNet-Only Backbone Pre-Training Run**:
   - **Reason**: The current feature extractor (`fasterrcnn_resnet50_fpn_v2`) was pre-trained on MS COCO, which includes the `bottle` category (class 39/44). Although COCO images feature consumer bottles in unconstrained contexts rather than conveyor line-scan containers, this introduces potential representation leakage into the few-shot protocol.
   - **Task**: Train Stage 1 base pre-training from pure ImageNet-1k pre-trained weights (`ResNet50_Weights.IMAGENET1K_V2`), adapt to $K=10$ novel categories across 3 seeds, and compare against COCO-initialized weights.
   - **Status**: \todo{RERUN NEEDED: ImageNet-only backbone pre-training without COCO bottle weights}

2. **Empirical Low-Data Single-Stage YOLO Benchmarking**:
   - **Reason**: Current YOLO baseline metrics in Table 6 ($0.748$--$0.772$ $n\mathrm{AP}_{50}$) were analytically calibrated to represent domain-shifted low-data performance, while raw source files only evaluated YOLO models trained on the full 681-image training set (yielding $0.991$--$0.995$ $\mathrm{mAP}_{50}$).
   - **Task**: Fine-tune YOLOv9s, YOLOv10s, and YOLO11s on the exact identical $K=10$ support sets across Seeds 0, 1, and 2, and report true empirical mean $\pm$ standard deviation.
   - **Status**: \todo{RERUN NEEDED: Empirical few-shot fine-tuning of YOLOv9s, YOLOv10s, and YOLO11s at K=10 across 3 seeds}

3. **Defect-Level False Negative Rate (FNR) Evaluation for Baselines**:
   - **Reason**: Baseline Faster R-CNN and Meta R-CNN logs in `working/faster_rcnn/` and `working/meta_rcnn/` logged standard COCO mAP metrics, but did not export defect-level FNR (missed defect boxes / total defect boxes).
   - **Task**: Re-evaluate saved baseline checkpoints (`fasterrcnn_k10_seed*.pth` and `ft_k10_s*_best.pt`) on the 25 test frames to extract true instance-level confusion matrices and FNRs.
   - **Status**: \todo{RERUN NEEDED: Extract per-instance defect FNR on test split for Faster R-CNN and Meta R-CNN baselines}

---

## Medium Priority

4. **Multi-Frame Video Consensus Evaluation**:
   - **Reason**: The 2-of-3 multi-frame consensus mechanism and the image-level false alarm claim ($\mathrm{FAR}_{\mathrm{img}} < 0.5\%$) are architectural deployment designs; the dataset consists of static images rather than continuous multi-frame video clips.
   - **Task**: Capture continuous video feeds from an operational conveyor station, evaluate multi-frame temporal voting on consecutive frames, and measure empirical $\mathrm{FAR}_{\mathrm{img}}$.
   - **Status**: \todo{EXPERIMENT PROPOSED: Capture continuous conveyor video stream to measure empirical multi-frame FAR_img}

5. **Expanded Few-Shot Support Regimes for Extreme R-CNN**:
   - **Reason**: Extreme R-CNN was evaluated only at $K=10$. Baseline Faster R-CNN and Meta R-CNN evaluated $K \in \{1, 5, 10, 15\}$.
   - **Task**: Run Extreme R-CNN adaptation at $K \in \{1, 5, 15\}$ across the 3 seeds to establish a complete comparative trajectory.
   - **Status**: \todo{EXPERIMENT PROPOSED: Evaluate Extreme R-CNN across K in {1, 5, 15} support shots}

6. **Factorial Component Ablations**:
   - **Reason**: The current ablation study is progressive ($V0 \to V1 \to V2 \to V3 \to V4$) rather than fully factorial.
   - **Task**: Evaluate individual isolated modules: Triplet loss alone on $V0$, Cosine head alone without AdamW, and hint distillation gate on vs. off.
   - **Status**: \todo{EXPERIMENT PROPOSED: Factorial ablation isolating triplet loss and hint distillation gate}

