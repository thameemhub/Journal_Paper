# Supplementary Material: Dataset Sources, Attribution, and Licences

This document provides full provenance, source repository locations, creator attributions, and licence disclosures for the container inspection benchmarks evaluated in the manuscript. All datasets are distributed under open Creative Commons licences, and their respective creators retain copyright as specified below.

---

## 1. Primary Packaging Dataset

- **Neutral Label:** Primary Dataset
- **Full Benchmark Name:** Bottle Defect Detection Dataset
- **Repository Provider:** Roboflow Universe
- **Direct Repository URI:** [https://universe.roboflow.com/bottle-defect/bottle-defect-detection](https://universe.roboflow.com/bottle-defect/bottle-defect-detection)
- **Version:** v1 (Exported 2023)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Attribution & Creator Credit:** Roboflow Universe Community / Bottle Defect Project Contributors.
- **Modifications / Usage:** Held-out partitioning into train (681 frames), validation (10 frames), and test (25 frames) splits. Categorical mapping formalized into base categories (`cap`, `label`, `not-crumbled`) and novel few-shot categories (`no-cap`, `crumbled`).

---

## 2. External Transfer Benchmark A

- **Neutral Label:** External Dataset A
- **Full Benchmark Name:** Bottle Cap Defect Detection Benchmark (doanv1)
- **Repository Provider:** Roboflow Universe
- **Direct Repository URI:** [https://universe.roboflow.com/vinh/doanv1](https://universe.roboflow.com/vinh/doanv1)
- **Version:** v1 (Exported 2024)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Attribution & Creator Credit:** Vinh / Roboflow Universe Community.
- **Modifications / Usage:** Evaluated on held-out test split (334 images). Annotations mapped to base class `cap` (intact and defect closures) and novel class `no-cap` (missing closure) for zero-shot domain transfer evaluation ($K=0$).

---

## 3. External Transfer Benchmark B

- **Neutral Label:** External Dataset B
- **Full Benchmark Name:** Industrial Bottle Cap Quality Inspection Dataset (cap-2)
- **Repository Provider:** Roboflow Universe
- **Direct Repository URI:** [https://universe.roboflow.com/caps-u6xf/cap-2](https://universe.roboflow.com/caps-u6xf/cap-2)
- **Version:** v1 (Exported 2024)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Attribution & Creator Credit:** caps-u6xf / Roboflow Universe Community.
- **Modifications / Usage:** Evaluated on held-out test split (200 images). Annotations mapped to base class `cap` and novel class `no-cap` for zero-shot domain transfer evaluation ($K=0$).

---

## 4. External Transfer Benchmark C

- **Neutral Label:** External Dataset C
- **Full Benchmark Name:** Crashed Plastic Bottle Deformation Benchmark (crashed-bottle-detection)
- **Repository Provider:** Roboflow Universe
- **Direct Repository URI:** [https://universe.roboflow.com/n-e-2b1vz/crashed-bottle-detection](https://universe.roboflow.com/n-e-2b1vz/crashed-bottle-detection)
- **Version:** v1 (Exported 2024)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Attribution & Creator Credit:** n-e-2b1vz / Roboflow Universe Community.
- **Modifications / Usage:** Evaluated on held-out test split (4 images). Annotations mapped to base class `not-crumbled` (`Plastic bottle`) and novel class `crumbled` (`Crushed`) for zero-shot domain transfer evaluation ($K=0$).

---

## 5. External Transfer Benchmark D

- **Neutral Label:** External Dataset D
- **Full Benchmark Name:** Crushed Bottle Recycling Defect Dataset (crushed-bottles)
- **Repository Provider:** Roboflow Universe
- **Direct Repository URI:** [https://universe.roboflow.com/ecovision/crushed-bottles](https://universe.roboflow.com/ecovision/crushed-bottles)
- **Version:** v1 (Exported 2024)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Attribution & Creator Credit:** EcoVision / Roboflow Universe Community.
- **Modifications / Usage:** Evaluated on held-out test split (56 images). Annotations mapped to novel category `crumbled` (`crushed-bottles`) for zero-shot domain transfer evaluation ($K=0$). Base class retention omitted due to absence of base annotations.

---

## 6. Terms of Use and Creative Commons Compliance

All five datasets are distributed under the Creative Commons Attribution 4.0 International (CC BY 4.0) licence:
- **Sharing and Adaptation:** Permitted for academic, scientific, and commercial reproduction and benchmarking.
- **Attribution:** Satisfied via this disclosure document, which specifies creators, repository links, license titles, and indications of categorical mapping.
- **Redistribution Constraints:** None of the utilized licenses prohibit redistribution or impose share-alike / non-commercial restrictions.

