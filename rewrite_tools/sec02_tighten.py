import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\02_related_work.tex'
s = io.open(p, encoding='utf-8', newline='').read()
R = [
    (r'Few-shot learning (FSL) aims to generalize to novel visual concepts from very few labeled support examples~\citep{wang2021fewdefect}. Early methods fall into',
     r'Few-shot learning (FSL) generalizes to novel visual concepts from very few labeled examples~\citep{wang2021fewdefect}. Early methods are'),
    (r'Pre-training on large datasets such as ImageNet~\citep{russakovsky2015imagenet} provides general representation priors, and \citet{wang2020frustratingly} showed that standard transfer learning (pre-training on base classes, then fine-tuning only the final projection heads) substantially outperformed more elaborate meta-learning on few-shot benchmarks. This approach, TFA, became a widely used baseline.',
     r'Pre-training on large datasets such as ImageNet~\citep{russakovsky2015imagenet} provides general representation priors. \citet{wang2020frustratingly} showed that standard transfer learning, pre-training on base classes and then fine-tuning only the final projection heads, substantially outperformed more elaborate meta-learning on few-shot benchmarks; this approach, TFA, became a widely used baseline.'),
    (r'FSOD extends few-shot recognition to joint localization and classification, which adds background-foreground confusion, proposal-generation bottlenecks, and images with several objects~',
     r'FSOD adds localization to few-shot recognition, and with it background-foreground confusion, proposal-generation bottlenecks, and multi-object images~'),
    (r'added meta-learning through a Predictor-head Remodeling Network (PRN), which turns support bounding-box features into class-attentive vectors for channel-wise soft attention over region-of-interest (RoI) query features. \citet{fan2020few} developed Attention-RPN and multi-relation heads, which filter candidate proposals with attention maps derived from the support set.',
     r'added meta-learning through a Predictor-head Remodeling Network (PRN): support bounding-box features become class-attentive vectors for channel-wise soft attention over region-of-interest (RoI) query features. \citet{fan2020few} developed Attention-RPN and multi-relation heads, which filter candidate proposals with support-derived attention maps.'),
    (r'a Siamese metric triplet loss within TFA and reaches competitive',
     r'a Siamese metric triplet loss within TFA, reaching competitive'),
    (r'from a teacher network to a student network through',
     r'from a teacher to a student network through'),
    (r'\citet{romero2015fitnets} proposed \textit{FitNets}, introducing hint distillation, in which intermediate student representations are guided toward teacher representations by a squared $\mathcal{L}_2$ loss.',
     r'\citet{romero2015fitnets} proposed \textit{FitNets}, whose hint distillation guides intermediate student representations toward those of the teacher with a squared $\mathcal{L}_2$ loss.'),
    (r'Deep metric learning organizes the embedding space so that distances carry class information. FaceNet~', r'FaceNet~'),
    (r'in which distances correspond to identity similarity. The triplet margin objective $\mathcal{D}(x_a, x_p) + m \le \mathcal{D}(x_a, x_n)$ drives this separation.',
     r'in which distances correspond to identity similarity, through the margin objective $\mathcal{D}(x_a, x_p) + m \le \mathcal{D}(x_a, x_n)$.'),
    (r'\citet{tabernik2020segmentation} demonstrated compact deep architectures for surface anomaly segmentation trained with very few defective examples, and \citet{park2020surface}',
     r'\citet{tabernik2020segmentation} demonstrated compact deep architectures for surface anomaly segmentation with few defective examples. \citet{park2020surface}'),
    (r'For container packaging, \citet{zhou2019bottle} studied automated visual inspection in high-speed bottle production and showed',
     r'In high-speed bottle production, \citet{zhou2019bottle} showed'),
    (r'which is one reason to use instance-level detectors.', r'which favors instance-level detectors.'),
    (r'Recent YOLO models, including YOLOv9 with programmable gradient information~\citep{wang2024yolov9}, the non-maximum suppression (NMS)-free YOLOv10~\citep{wang2024yolov10}, and YOLO11~\citep{jocher2024yolo11}, combine spatial pyramid pooling, multi-scale feature fusion, and dual label assignments to deliver high throughput on industrial edge workstations. These models achieve low latency under full supervision, but their performance with very few labels ($K \le 10$) may be limited. As dense single-stage predictors, they have no decoupled RoI stage on which metric learning and distillation can act, which may make them prone to overfitting on sparse support instances.',
     r'Recent YOLO models (programmable-gradient YOLOv9~\citep{wang2024yolov9}, non-maximum suppression (NMS)-free YOLOv10~\citep{wang2024yolov10}, and YOLO11~\citep{jocher2024yolo11}) combine spatial pyramid pooling, multi-scale feature fusion, and dual label assignments for high throughput on industrial edge workstations. They achieve low latency under full supervision, but may be limited with very few labels ($K \le 10$). Dense single-stage predictors have no decoupled RoI stage for metric learning and distillation to act on, and may overfit sparse support instances.'),
    (r'Three gaps motivate this work: (i) to our knowledge, Extreme R-CNN has not been adapted to or evaluated on industrial packaging defect detection, and several of its hyperparameters are undocumented; (ii) FSOD studies report mainly academic $\mathrm{mAP}$, which can hide defect escape rates that would be unacceptable on a production line; and (iii) in the work reviewed here,',
     r'Three gaps motivate this work. (i) To our knowledge, Extreme R-CNN has not been adapted to or evaluated on industrial packaging defect detection, and several of its hyperparameters are undocumented. (ii) FSOD studies report mainly academic $\mathrm{mAP}$, which can hide defect escape rates that a production line would not accept. (iii) In the work reviewed here,'),
]
for a, b in R:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
