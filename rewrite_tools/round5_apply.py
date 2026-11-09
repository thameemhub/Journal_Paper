"""Round 5: U47, V2, C1, C2, C4, C5, C6, C7. Each replacement must match exactly once."""
import io
B = 'C:\\Journal_Paper\\manuscript\\sections_rewritten\\'
EDITS = [
    # U47 (with author corrections: escaped \%, "under 32 pixels")
    ('01_introduction.tex',
     r'spans hundreds of pixels and covers $45$--$60\%$ of the image area. A missing closure (\textit{no-cap}) is far smaller: its median bounding box is $117.0 \times 50.0$ pixels, and $22.8\%$ of these boxes are under 32 pixels wide (Table~\ref{tab:box_scale_stats}).',
     r'spans hundreds of pixels and has a median relative area of $61.1\%$. A missing closure (\textit{no-cap}) is far smaller: its median bounding box is $117.0 \times 50.0$ pixels, and $22.8\%$ of these boxes are under 32 pixels (Table~\ref{tab:box_scale_stats}).'),
    # V2
    ('06_implementation_details.tex',
     r'on an NVIDIA Tesla GPU with 16 GB VRAM',
     r'on an NVIDIA Tesla T4 GPU with 16 GB VRAM'),
    # C1
    ('02_related_work.tex',
     r'Siamese Neural Networks~\citep{koch2015siamese} pioneered pairwise verification using two weight-sharing branches optimized with a contrastive loss.',
     r'Siamese Neural Networks~\citep{koch2015siamese} applied pairwise verification with two weight-sharing branches to one-shot recognition.'),
    # C2
    ('02_related_work.tex',
     r'FSRW~\citep{kang2019few} used a support reweighting module',
     r'FSRW~\citep{kang2019few}, built on a single-stage detector, used a support reweighting module'),
    # C4 (author-approved exception: describes FaceNet, not our loss)
    ('02_related_work.tex',
     r'FaceNet~\citep{schroff2015facenet} introduced the triplet loss, mapping images',
     r'FaceNet~\citep{schroff2015facenet} trained embeddings with a triplet loss, mapping images'),
    # C5
    ('02_related_work.tex',
     r'Cosine similarity, which projects representations onto the unit hypersphere, eliminates the scale variance induced by varying bounding-box dimensions~\citep{wang2020frustratingly,zhang2024extreme}.',
     r'Cosine similarity, which projects representations onto the unit hypersphere, removes the dependence of classification scores on feature magnitude~\citep{wang2020frustratingly,zhang2024extreme}.'),
    # C6
    ('02_related_work.tex',
     r'Focal Loss and RetinaNet~\citep{lin2017focal} solved the foreground-background imbalance, enabling real-time deployment.',
     r'Focal Loss and RetinaNet~\citep{lin2017focal} addressed the foreground-background class imbalance of dense detectors, enabling real-time deployment.'),
    # C7
    ('02_related_work.tex',
     r'and YOLO11~\citep{jocher2024yolo11}) combine spatial pyramid pooling, multi-scale feature fusion, and dual label assignments for high throughput on industrial edge workstations.',
     r'and YOLO11~\citep{jocher2024yolo11}) use spatial pyramid pooling and multi-scale feature fusion, and YOLOv10 adds dual label assignments for NMS-free training; all target high throughput.'),
]
for fn, old, new in EDITS:
    p = B + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == 1, (fn, s.count(old), old[:70])
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
    print('ok', fn, old[:40])
