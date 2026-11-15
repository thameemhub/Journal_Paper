# `\todo` removal: before and after (for approval, nothing applied)

Date: 2026-11-15. Your choice: **(a) the model was initialized from MS COCO-pretrained weights.** The `\todo` goes, the leakage disclosure stays, and no claim about the effect of the initialization on the results is added.

Three places are involved. For two of them there is a choice that only you can make, because it depends on a fact I cannot confirm from the files. My recommended variant is marked.

## 1. The `\todo` sentence

`sections_rewritten/06_implementation_details.tex`, line 8, last sentence of the disclosure paragraph (page 27).

| | Text |
|---|---|
| **Before** | ...this initialization is a potential source of categorical representation leakage. An ImageNet-only initialized adaptation benchmark is logged for future empirical comparison (`\todo{RERUN: ImageNet-only pre-training}`). |
| **After, variant 1A (recommended)** | ...this initialization is a potential source of categorical representation leakage. |
| **After, variant 1B** | ...this initialization is a potential source of categorical representation leakage. We did not run a comparison with ImageNet-only initialization. |

- **1A** deletes the sentence. It says nothing that needs confirming.
- **1B** needs you to confirm that no ImageNet-only run was made. I found none in the project, but I cannot know what exists outside it.

Source change for 1A: the text from ` An ImageNet-only initialized` to `pre-training\}}).` is removed, 161 characters in the source (it ends the paragraph). Nothing else on the line changes.

## 2. Section 6.1: the statement of what was used

Same line, first sentence of the disclosure paragraph (page 26).

| | Text |
|---|---|
| **Before** | **Potential Representation Leakage Disclosure:** The backbone is initialized with torchvision's default MS COCO pre-trained weights. |
| **After, variant 2A (recommended)** | unchanged |
| **After, variant 2B** | **Potential Representation Leakage Disclosure:** The detector (backbone, FPN, RPN, and box head) is initialized with torchvision's default MS COCO pre-trained weights. |

- **2A:** the sentence already states plainly what you confirmed. No change.
- **2B** is more exact if the notebook in the project is the code that produced the results. `Model_CODE/Model.ipynb`, cell 7, calls `fasterrcnn_resnet50_fpn_v2(weights=FasterRCNN_ResNet50_FPN_V2_Weights.COCO_V1, ...)`, which loads the COCO weights of the whole detector and not of the backbone alone. You confirmed "the backbone was initialized from MS COCO-pretrained weights", so I recommend 2A and would use 2B only if you confirm it.

The rest of the paragraph stays as it is in both variants: "MS COCO contains the *bottle* category (class index 39/44), so the early convolutional filters already encode edge and shape features of container boundaries. Industrial conveyor line-scan images differ from COCO photographs in lighting, perspective, and resolution, but under formal few-shot benchmark protocols this initialization is a potential source of categorical representation leakage."

The first paragraph of Section 6.1 ("The feature extractor is the PyTorch/torchvision Faster R-CNN with a ResNet-50-FPN v2 backbone...") is not changed.

## 3. Algorithm 1, line 2

`sections_rewritten/04_proposed_methodology.tex`, line 285 (page 21). Only the initialization wording changes. Nothing else in the algorithm is touched.

| | Text |
|---|---|
| **Before** | Init M(θ) with COCO-pretrained ResNet-50-FPN v2 weights (see Section 6.1 for label leakage disclosure). |
| **After** | Init M(θ) with MS COCO pre-trained ResNet-50-FPN v2 weights (see the Potential Representation Leakage Disclosure in Section 6.1). |

In the source:

```latex
% before
\STATE Init $\mathcal{M}(\theta)$ with COCO-pretrained ResNet-50-FPN~v2 weights (see Section~\ref{subsec:base_pretraining_details} for label leakage disclosure).
% after
\STATE Init $\mathcal{M}(\theta)$ with MS COCO pre-trained ResNet-50-FPN~v2 weights (see the Potential Representation Leakage Disclosure in Section~\ref{subsec:base_pretraining_details}).
```

Two things change: "COCO-pretrained" becomes "MS COCO pre-trained", as written in Section 6.1, and "label leakage disclosure" becomes the name of the paragraph. The line is about 25 characters longer. It takes two lines in the algorithm now; I will report whether it still does.

## Effect on the page

The disclosure paragraph loses about two lines on page 27 with variant 1A. I will report every line, float or page break that moves, in both PDFs.

## If you approve

1. Commit both repositories (before).
2. Apply the variants you choose, byte-exact.
3. Rebuild both PDFs; report page counts and anything that moved.
4. Value-integrity script (must pass; Tables 6-13 and Figs. 12-16 byte-identical).
5. Source scan and PDF text scan: no `\todo`, no fragment.
6. Commit (after), rebuild the Overleaf folder, and save the new dated PDF.

**Your approval:**

- [ ] `\todo` sentence: 1A (delete) / 1B (replace with "We did not run...")
- [ ] Section 6.1 sentence: 2A (unchanged) / 2B ("The detector (backbone, FPN, RPN, and box head)...")
- [ ] Algorithm 1 line 2: as shown
