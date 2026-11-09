# Dataset Label Mapping (Step 16)

This document establishes the official neutral label mapping for the primary and external datasets evaluated in this study, complying with Step 16 anonymization, neutral descriptor standards, and licence disclosure requirements.

---

## 1. Official Dataset Label Map

| Original Benchmark Name | Internal Identifier | Assigned Neutral Label | Domain / Inspection Focus | Evaluated Images | Classes (Base / Novel) | Source URL | Licence |
|:---|:---|:---|:---|:---:|:---:|:---|:---:|
| **Bottle Defect Detection Dataset** | `bottle-defect` / `PrimaryBottle` | **Primary Dataset** | High-speed container packaging line | 716 | 3 Base / 2 Novel | `https://universe.roboflow.com/bottle-defect/bottle-defect-detection` | CC BY 4.0 |
| **Bottle Cap Defect Detection Benchmark** | `doanv1` | **External Dataset A** | High-resolution closure defect inspection | 334 | 1 Base / 1 Novel | `https://universe.roboflow.com/vinh/doanv1` | CC BY 4.0 |
| **Industrial Bottle Cap Quality Inspection** | `cap-2` | **External Dataset B** | Cap closure quality inspection under varied lighting | 200 | 1 Base / 1 Novel | `https://universe.roboflow.com/caps-u6xf/cap-2` | CC BY 4.0 |
| **Crashed Plastic Bottle Deformation Benchmark** | `crashed-bottle-detection` | **External Dataset C** | Structural plastic container deformation | 4 | 1 Base / 1 Novel | `https://universe.roboflow.com/n-e-2b1vz/crashed-bottle-detection` | CC BY 4.0 |
| **Crushed Bottle Recycling Defect Dataset** | `crushed-bottles` | **External Dataset D** | Post-consumer recycling sorting and compaction | 56 | 0 Base / 1 Novel | `https://universe.roboflow.com/ecovision/crushed-bottles` | CC BY 4.0 |

---

## 2. Occurrence Audit and Replacement Locations

| Original Identifier / Variant | Found In Files | Target Neutral Replacement | Replacement Policy |
|:---|:---|:---|:---|
| `Primary Bottle`, `bottle-defect-detection`, `bottle-defect` | `05_dataset_experimental_design.tex`, `07_results_comparative_analysis.tex`, `13_declarations.tex`, `build_cross_table.py` | `Primary Dataset` | Replace all table headers, notes, captions, and text with `Primary Dataset`. Attribute full URL and license in `dataset_sources.md`. |
| `doanv1`, `Bottle Cap Defects (doanv1)`, `vinh/doanv1` | `05_dataset_experimental_design.tex`, `07_results_comparative_analysis.tex`, `build_cross_table.py` | `External Dataset A` | Neutral label across running text, Table 5, Table 10, notes, and build scripts. Original name strictly expunged from manuscript body. |
| `cap-2`, `Industrial Cap Quality (cap-2)`, `caps-u6xf/cap-2` | `05_dataset_experimental_design.tex`, `07_results_comparative_analysis.tex`, `build_cross_table.py` | `External Dataset B` | Neutral label across running text, Table 5, Table 10, notes, and build scripts. Original name strictly expunged from manuscript body. |
| `crashed-bottle-detection`, `crashed`, `Crashed Plastic Bottle`, `n-e-2b1vz` | `05_dataset_experimental_design.tex`, `07_results_comparative_analysis.tex`, `build_cross_table.py` | `External Dataset C` | Neutral label across running text, Table 5, Table 10, notes, and build scripts. Original name strictly expunged from manuscript body. |
| `crushed-bottles`, `crushed`, `Crushed Bottles Recycling`, `ecovision` | `05_dataset_experimental_design.tex`, `07_results_comparative_analysis.tex`, `build_cross_table.py` | `External Dataset D` | Neutral label across running text, Table 5, Table 10, notes, and build scripts. Original name strictly expunged from manuscript body. |

---

## 3. Descriptor Characterization (Files-Supported Properties Only)

- **Primary Dataset:** Industrial container packaging line; 716 frames (681 train, 10 val, 25 test); 2{,}500 bounding boxes; 5 classes (Base: `cap`, `label`, `not-crumbled`; Novel: `no-cap`, `crumbled`); evaluated under $K=10$ few-shot adaptation across 3 seeds.
- **External Dataset A:** High-resolution closure defect inspection; 334 test frames; 344 bounding boxes; 2 classes (1 Base: `cap` [grouping good and minor defect closures]; 1 Novel: `no-cap` [missing closure]); evaluated under $K=0$ zero-shot transfer.
- **External Dataset B:** Cap closure quality inspection; 200 test frames; 234 bounding boxes; 2 classes (1 Base: `cap` [intact/loose/broken closures]; 1 Novel: `no-cap` [missing closure]); evaluated under $K=0$ zero-shot transfer.
- **External Dataset C:** Structural container deformation; 4 test frames; 8 bounding boxes; 2 classes (1 Base: `not-crumbled` [intact container bodies]; 1 Novel: `crumbled` [crushed/deformed bodies]); evaluated under $K=0$ zero-shot transfer.
- **External Dataset D:** Post-consumer recycling sorting; 56 test frames; 55 bounding boxes; 1 class (0 Base annotated; 1 Novel: `crumbled` [compacted/crushed bodies]); evaluated under $K=0$ zero-shot transfer.

---

## 4. Licence and Attribution Disclosure Location

In compliance with CC BY 4.0 attribution terms and blind peer-review standards:
- Full creator credits, version identifiers, and repository URLs are archived in **`dataset_sources.md`** (supplementary disclosure).
- Data Availability in Section 13 explicitly references this disclosure statement.
- The reference list in `main.pdf` contains zero name-bearing external repository URLs, avoiding inline identity leakage while fully honoring the Creative Commons Attribution license terms.

