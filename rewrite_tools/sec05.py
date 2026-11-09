import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\05_dataset_experimental_design.tex'
L = io.open(p, encoding='utf-8', newline='').read().split('\n')


def grab(n, start, end):
    s = L[n - 1]; i = s.index(start); j = s.index(end, i) + len(end); return s[i:j]


V143 = grab(143, 'This diversity tests whether', 'without target-domain retraining.')  # triplet mention (metric separation)

NEW = {
6: ('The empirical investigation is conducted',
    r'We use an industrial container packaging dataset collected along a high-speed conveyor testbed under controlled factory illumination and optical operating conditions. It contains 716 high-resolution RGB frames, split into a training set of 681 frames, a validation set of 10 frames, and a held-out test set of 25 frames. Annotations are axis-aligned bounding boxes in the standard MS COCO format.'),
8: ('The multi-stage dataset partitioning',
    r'Fig.~\ref{fig:dataset_splits} shows the partitioning and support sampling protocol.'),
17: ('Figure~\\ref{fig:dataset_splits} illustrates',
     r'The full corpus (716 frames, 2{,}500 boxes, five categories) is divided into training (681 frames, 2{,}378 boxes), validation (10 frames, 30 boxes), and held-out test (25 frames, 92 boxes) splits (Fig.~\ref{fig:dataset_splits}). The base training set is the training split with novel annotations removed. Class-stratified support sampling draws $K=10$ instances per category from the training pool for each of three seeds ($\mathcal{S} \in \{0, 1, 2\}$). The test split has no temporal overlap with the training data, as checked by the leakage audit below.'),
19: ('The detailed distribution of images',
     r'Table~\ref{tab:dataset_counts} gives the number of images and annotated boxes in each category.'),
42: ('\\tablenote{Partition counts extracted',
     r'\tablenote{Partition counts from the dataset metadata. Novel annotations in the training split are removed for base training.}'),
47: ('A defining challenge of industrial container inspection',
     r'Box geometry varies widely across classes in this task. In general benchmarks such as PASCAL VOC or MS COCO, objects occupy more balanced proportions of the image; here, component sizes differ by an order of magnitude.'),
49: ('The quantitative geometric statistics',
     r'Table~\ref{tab:box_scale_stats} summarizes the box statistics for each category.'),
72: ('As documented in Table~\\ref{tab:box_scale_stats}',
     r'Structural deformations (\textit{crumbled}) are large targets in Table~\ref{tab:box_scale_stats}, with a median relative area of $61.1\%$ and median boxes of $304 \times 510$ pixels; no \textit{crumbled} or \textit{not-crumbled} instance is under 32 pixels. Missing closures (\textit{no-cap}) and intact caps (\textit{cap}) have median relative areas of only $12.1\%$ and $9.7\%$, respectively, and $24.7\%$ of \textit{cap} instances and $22.8\%$ of \textit{no-cap} instances are under 32 pixels. Feature pyramids downsample the input by factors of 16 ($P_4$) and 32 ($P_5$), so a 30-pixel cap covers only 1 to 2 spatial activations at the coarse levels. This disparity may explain why unguided sample synthesis is risky for small closure defects, and it suggests that they need multi-scale training and high-resolution inputs.'),
76: ('A notorious vulnerability',
     r'Datasets captured from continuous conveyor video are prone to temporal near-duplicate leakage~\citep{czimmermann2020visual}. If adjacent frames are split arbitrarily across training, validation, and test sets, test accuracy is inflated, because the detector can memorize the same container under the same conveyor lighting.'),
78: ('To verify the scientific integrity',
     r'We therefore audited the splits for leakage. We computed pairwise perceptual hashes and normalized mean squared error (NMSE) matrices across all 716 frames, and checked every image pair with perceptual similarity above 95\% for session and bottle identity. All 25 test frames come from distinct packaging sessions and unique physical containers, with no temporal overlap with the 681 training images, so the reported test results are not inflated by near-duplicate frames.'),
82: ('To evaluate adaptation stability',
     r'Following standard FSOD protocols~\citep{wang2020frustratingly}, we build balanced support sets $\mathcal{D}_{\mathrm{support}}$ with $K = 10$ instances per category by class-stratified random sampling from the base training split: for each class $c \in \mathcal{C}$, exactly $K$ bounding boxes are drawn together with their source images.'),
84: ('This balanced sampling guarantees',
     r'The model thus receives exactly 10 instances for each of the five categories ($5 \times 10 = 50$ target instances in total). Because low-data results depend strongly on which examples are sampled, all few-shot models are evaluated with three independent support seeds:'),
88: ('Every result in this paper',
     r'Few-shot results are reported as the empirical mean ($\mu$) and sample standard deviation ($\sigma$) over these three seeds.'),
92: ('To place our industrial container packaging study',
     r'Table~\ref{tab:related_datasets} compares our dataset with public defect detection and anomaly localization benchmarks.'),
117: ('As summarized in Table~\\ref{tab:related_datasets}',
      r'Widely used benchmarks such as MVTec AD~\citep{bergmann2021mvtec} and BTAD~\citep{mishra2021vtadl} target unsupervised surface anomaly detection via reconstruction error on defect-free samples, which does not distinguish co-occurring functional packaging elements (Table~\ref{tab:related_datasets}). NEU-DET~\citep{he2019surface} provides bounding-box annotations but covers dense metallic strip inspection. None of these benchmarks has the few-shot, multi-component setting studied here, in which large wall collapses and small closure threads must be localized in the same image within 100\,ms conveyor cycle windows.'),
121: ('To evaluate the domain transfer capability',
      r'To test transfer beyond the primary dataset, we also evaluate Extreme R-CNN on four container and packaging defect inspection benchmarks, External Datasets A, B, C, and D. All are publicly available under the CC~BY~4.0 license in MS~COCO JSON format, and we evaluate on their held-out test splits. Attribution, repository sources, and creator credits are given in the supplementary dataset documentation and the Data Availability statement. Table~\ref{tab:cross_dataset_specs} summarizes their specifications.'),
140: ('\\tablenote{Specifications of primary dataset',
      r'\tablenote{Specifications of the primary dataset and the four external benchmarks (CC BY 4.0). Image counts are the held-out test splits used for cross-domain transfer. External Dataset C ($N=4$ test images) is an exploratory small-sample split, and External Dataset D contains zero base categories. Full source attributions are provided in the Data Availability statement.}'),
143: ('Table~\\ref{tab:cross_dataset_specs} catalogs',
      r'The external benchmarks cover packaging closure defects (External Datasets A and B) and structural container collapses (External Datasets C and D), as listed in Table~\ref{tab:cross_dataset_specs}. ' + V143),
}
for n, (start, new) in NEW.items():
    assert L[n - 1].startswith(start), (n, L[n - 1][:70])
    L[n - 1] = new
io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
print('ok', len(NEW))
