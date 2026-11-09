# HEADER, FOOTER, AND FRONT-PAGE AUDIT REPORT

**Manuscript:** Extreme R-CNN for Few-Shot Industrial Inspection  
**Class:** `ws-ijprai` (World Scientific, *International Journal of Pattern Recognition and Artificial Intelligence*)  
**Audit Date:** November 6, 2026  
**Total Document Pages:** 53  

---

## 1. Official Template Standard vs. Manuscript Output

| Item | Template Specification (`ws-ijprai.cls` & `ws-ijprai.tex`) | Manuscript Page 1 | Manuscript Page 2 (Even) | Manuscript Page 3 (Odd) | Manuscript Page 53 (Last) | Status |
|---|---|---|---|---|---|---|
| **Top Publisher Block** | `\catchline{}{}{}{}{}` prints journal name & copyright line in 8pt (`\footnotesize`). No invented DOI/volume. | `International Journal of Pattern Recognition` / `and Artificial Intelligence` / `© World Scientific Publishing Company` | None (empty) | None (empty) | None (empty) | **PASS** |
| **Top Draft/Crop Line** | `ws-ijprai.cls` line 1107 prints `\wsdraftnote`: `\today\quad\currenttime\qquad\jobname` above cropmarks. | `November 6, 2026 13:29 main_ijprai` | `November 6, 2026 13:29 main_ijprai` | `November 6, 2026 13:29 main_ijprai` | `November 6, 2026 13:29 main_ijprai` | **PASS** (Native class behavior) |
| **Running Head (Verso / Even)** | Outer left: Page number (upright roman). Centered/right: Author names in 8pt italic (`\rhfont\leftmark`). | None (first page) | `2` (outer left), `M. T. S. Mohammed, L. N. and S. V. George` (centered italic) | N/A (Odd page) | N/A (Odd page) | **PASS** |
| **Running Head (Recto / Odd)** | Centered/left: Abbreviated paper title in 8pt italic (`\rhfont\rightmark`). Outer right: Page number (upright roman). | None (first page) | N/A (Even page) | `Extreme R-CNN for Few-Shot Industrial Inspection` (centered italic), `3` (outer right) | `Extreme R-CNN for Few-Shot Industrial Inspection` (centered italic), `53` (outer right) | **PASS** |
| **Running Head Title Length** | Shortened title $\le 8$ words (`ws-ijprai.tex` line 225). | N/A | N/A | "Extreme R-CNN for Few-Shot Industrial Inspection" (7 words, single line). | Single line, no overflow. | **PASS** |
| **Page Numbering** | Continuous Arabic numbering from 1 to end (`\thepage`). | `1` centered in footer. | `2` in running head. | `3` in running head. | `53` in running head. | **PASS** |
| **Footers** | Even/odd pages have empty footer (`\@evenfoot`, `\@oddfoot` empty). First page has centered page number. | Centered `1` + corresponding author footnote. | Empty (no footer line). | Empty (no footer line). | Empty (no footer line). | **PASS** |
| **Title Block Layout** | Title (10pt bold, centered, max 3 lines); Authors (8pt roman, centered); Affiliations (8pt italic, centered); `history` block; Abstract (8pt, 18pt indent); Keywords (8pt). | Exact template layout followed. History block dates left as `(Day Month Year)`. | N/A | N/A | N/A | **PASS** |
| **Class Overrides** | Zero forbidden layout packages (`geometry`, `fancyhdr`, `setspace` forbidden). | No `geometry`, no `fancyhdr`, no `setspace`. | None | None | None | **PASS** |

---

## 2. Evaluation Summary
- **First Page:** **PASS** (Zero leftover Taylor & Francis elements; exact World Scientific publisher block, title, author, affiliation, history, and abstract layout).
- **Even Pages:** **PASS** (Compliant running head: `2  M. T. S. Mohammed, L. N. and S. V. George`, no footer).
- **Odd Pages:** **PASS** (Compliant running head: `Extreme R-CNN for Few-Shot Industrial Inspection  3`, no footer).
- **Last Page (Page 53):** **PASS** (Compliant running head: `Extreme R-CNN for Few-Shot Industrial Inspection  53`, no footer, clean biography placement).

