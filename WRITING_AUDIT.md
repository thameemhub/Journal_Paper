# Writing audit (Step 0, diagnosis only)

Manuscript: *Extreme R-CNN for Few-Shot Industrial Inspection: Adapting Multi-Scale Metric Distillation to High-Speed Container Defect Detection*
Target: IJPRAI (`ws-ijprai`)
Date: 2026-11-09
Source audited: `manuscript/main_ijprai.tex` (abstract) and `manuscript/sections/01–12_*.tex`, the files the original `main_ijprai.tex` actually inputs. No text has been edited.

Line numbers are **per file** (for example `04:L36` means `sections/04_proposed_methodology.tex`, line 36; `abs` means `main_ijprai.tex`, line 112). Raw script output with every hit is in `rewrite_tools/step0_raw_counts.md`; the scripts are `rewrite_tools/prose.py` and `rewrite_tools/audit.py`.

## 0. Setup notes (please confirm)

1. **Paths.** The original is at `C:\Journal_Paper\manuscript\main_ijprai.tex`, not the project root. Its sections, figures, `.cls`, `.bst` and `.bib` are all relative to `manuscript/`. So I created the working copy as `manuscript\main_ijprai_rewritten.tex`, which inputs `manuscript\sections_rewritten\*.tex` (byte-identical copies of `sections\*.tex` for now). The only difference from the original is the 13 `\input{sections_rewritten/...}` lines. The original files are untouched.
2. **Earlier round.** The root already held `WRITING_AUDIT.md`, `GLOSSARY.md`, `WRITING_FLAGS.md`, `before_after_excerpts.md` and `HUMANIZE_CHANGELOG.md` from a 2026-11-06 pass, which produced `main_ijprai_humanized.tex` and `sections_humanized/`. I copied all five into `archive_humanize_round_2026-11-06/` before writing this file. This audit starts again from the original, not from the humanized version.
3. **No git repo.** `C:\Journal_Paper` is not a git repository, so the "commit before and after each section" step cannot run. I can `git init` inside `manuscript/` (tracking only `.tex`/`.md`) if you want. Otherwise I will snapshot each section to `manuscript/sections_rewritten/_snapshots/`.
4. **Compiler.** `latexmk` and `pdflatex` are not installed. The project's earlier builds used Tectonic 0.15 (`working/tectonic_bin/tectonic.exe`), so I used it for the baseline. Baseline build of the unchanged working copy: exit 0, **53 pages**, 0 undefined references/citations, 0 overfull boxes. Existing warnings, which I will treat as the baseline: 7 × `algorithm.sty`/`algorithmic.sty` font-shape warnings, 6 × Tectonic `.bbl` consistency notes, 1 × "TeX rerun seems needed, but stopping at 6 passes". The baseline numbering is saved in `rewrite_tools/baseline_labels.txt`: Figs. 1–17, Tables 1–13, Algorithm 1, and 4 equation labels.

## 1. Habit counts (REWRITING GUIDELINES 1–11)

Running text here means prose only, excluding captions, tables, math and TikZ. It totals **12,740 words** in 578 sentences. The 10–20% target is therefore about 10,200–11,470 words.

### G1 Inflated wording: 65 hits

| Term | n | Locations |
|---|---|---|
| pristine | 11 | 01:L4, L6, L12; 03:L63; 04:L86; 05:L72; 08:L63; 09:L68, L94, L120; 11:L4 |
| delineates | 5 | 04:L36, L86, L273, L324; 10:L49 (all are figure narration) |
| foundational / fundamental(ly) | 10 | 01:L6, L26; 02:L8, L12, L24; 04:L40, L44, L96, L167, L264; 08:L8 |
| systematic(ally) | 6 | 01:L19; 04:L27, L53, L258; 05:L78; 08:L6 |
| comprehensive(ly) / granular | 6 | 04:L132; 07:L8, L12 (caption), L125 (caption), L146; 09:L8 |
| massive | 2 | 02:L8; 05:L72 |
| aggressive | 2 | 09:L94; 11:L4 |
| orchestrates, leveraging, harnesses, unforgiving, paramount, remarkable | 1 each | 03:L37; 01:L17; 02:L14; 01:L4; 01:L4; 01:L6 |
| pioneered, catalyzed, pillar, elegance, vanishingly | 1 each | 02:L6, L24, L24, L8, L6 |
| notorious, landscape, profoundly | 1 each | 05:L76, L92; 06:L34 |
| requisite, uninhibited, harmonizes, immutable, surgical | 1 each | 04:L64, L198, L242, L260, L273 |
| industrial-grade, actionable blueprint | 1 each | 08:L49; 12:L8 |
| encapsulates, elucidates, showcases, concerted, synergistic, holistic, transformative, outstanding, honest | 0 | none |
| robust / robustness (figurative) | 5 | 04:L311; 07:L144, L176; 08:L10; 09:L120 |

### G2 Reflexive sentence openers

Words named in the brief: **12**
- Crucially/Critically: 5 (03:L29, 04:L189, 05:L72, 07:L42, 12:L6)
- Furthermore: 2 (04:L40, L311)
- Notably: 1 (07:L42)
- Most importantly: 1 (08:L63)
- Consequently: 1 (04:L23)
- Specifically: 1 (03:L37)
- Moreover: 0
- Importantly: 0 (other than "Most importantly")

Other formulaic connective openers: **34**
- Concurrently: 4 (04:L23, L38, L64, L114)
- Finally: 5 (04:L15, L129, L260; 08:L16, L49)
- In parallel: 3 (02:L8, L12; 04:L122)
- In contrast: 8
- However: 7
- Conversely: 2
- In addition: 2
- Formally: 2
- One each: In tandem, Simultaneously, Conceptually, Mathematically

Section 04 alone has 22 of the 46. Many "However" and "In contrast" openers mark a real contrast and will stay.

### G3 Figure/table narration: 47 hits

Two kinds:

**(a) Paragraphs that walk through a figure box by box** and repeat its bold labels. There are 14:
- 04:L15 (Fig. 1)
- 04:L36 (Fig. 2)
- 04:L44 + L53 (Fig. 3, introduced twice and then listed as C1–C7)
- 04:L86 (Fig. 4)
- 04:L114 (Fig. 5)
- 04:L189 (Fig. 6)
- 04:L220 (Fig. 7)
- 04:L251 (Fig. 8)
- 04:L273 (Fig. 9)
- 04:L324 (Fig. 10)
- 05:L17 (Fig. 11)
- 08:L49 (Fig. 13)
- 09:L98 (Fig. 15, nearly a copy of its caption)
- 10:L49–53 (Fig. 17, as an itemized list)

**(b) One-sentence paragraphs that only announce a float.** There are 13:
- 04:L132 and 04:L275
- 05:L8, L19 and L49
- 07:L8, L46, L74, L121 and L152
- 08:L20
- 10:L12 and 10:L36 ("As documented in Table…")

The walkthroughs carry some content the method depends on, such as tensor sizes, P2–P6 and the gate position. That content will be kept and moved into the method prose.

### G5 Rhythm and structure
- **Sentences over 35 words: 64 of 578.** Section 04 has 26 of them. See §3.
- **Em dashes (`---`): 6 constructions.** These are 01:L4 (pair), 02:L8 (pair), 04:L167 (pair), 07:L83 and 09:L68. En-dash ranges such as `45--60\%` are correct and will stay.
- **Announce or recap padding: 20.** For example:
  - "The remainder of this manuscript…" (01:L26, which will be compressed and kept)
  - "As established in Section…" (04:L23)
  - "As demonstrated in our progressive ablation…" (04:L92)
  - "To provide transparent, rigorous, and verifiable architectural traceability…" (04:L44)
  - "To establish complete transparency…" (04:L315)
  - "As documented/As summarized/As reported in Table…" (05:L72, L117; 07:L176; 10:L36)
  - "To place our … within the broader landscape…" (05:L92)
- **"Rather than" contrasts: 5.** These are 04:L36, L68, L228 and L242, plus 07:L146. Most carry two real halves. 04:L36 ("Rather than using a shared predictor…") is decorative.
- **Reflexive three-item lists.** Examples: abstract (synthesis / distillation / decoupled heads); 01:L4 ("liquid spillage, contamination, and potential pneumatic jamming"); 02:L8; 04:L38; 04:L68 ("conveyor belt segments, mechanical guide rails, or lighting reflections"); 04:L326 ("airborne dust, container condensation, or specular conveyor reflections"); 09:L120 ("three operational advantages" as (i)–(iii)); 12:L4. Some are real enumerations, such as the three paradigms in 07:L6.
- **Paragraph template.** Most Section 04 subsections follow the same pattern: motivation, "illustrated in Figure X", a box-by-box walkthrough, a mechanism, and then a claim that it "ensures/prevents".

### G6 Certainty without isolating evidence: 122 certainty verbs

These include ensure, prevent, guarantee, confirm, demonstrate, validate, eliminate and resolve. About 70 refer to protocol facts ("validation split", "ensures exactly 10 instances") and are fine. The ones that need calibrated wording attribute a cause that no ablation isolates, or generalize past 25 test images and 3 seeds. They are listed in §6 (items U10–U45).

### G7 Voice
Section 04 relies on passive constructions with abstract subjects, for example "The structural topology of this baseline is illustrated in…" (04:L6) and "the end-to-end industrial inspection and adaptation progression is illustrated in…" (04:L315). The authors' own actions are often given to "the architecture" or "the framework", as in "the architecture guarantees…" (04:L264) and "Extreme R-CNN ensures orthogonal gradient propagation" (04:L40). "We" appears mainly in Sections 01, 05 and 07.

### G8 Vague intensifiers: 111 hits

| Term | n | Example where a measured value already exists nearby |
|---|---|---|
| strict / strictly | 19 | 04:L162 "updating strictly the final predictor layers" (number: 30,744 parameters, same sentence) |
| severe / severely | 15 | 08:L57 "severe performance degradation" (4.2 pp, same paragraph); 07:L83 "plateaus severely" (64.7 → 67.2 → 68.4, Table 7) |
| collapse(s/ing) | 15 | 07:L83 "base class accuracy collapsing" (78.5 → 58.6); 08:L57 "Novel mAP50 collapses by 4.2 pp" |
| exclusively | 8 | 04:L165 (×2), L189, L198 |
| substantial(ly) | 7 | 07:L40 "substantially outperforming" (numbers in same sentence); 08:L63 "substantial performance gains" (11.2 pp, next sentence) |
| completely / entirely / merely | 9 | 08:L8 "completely frozen… entirely… merely 30,744" |
| leading | 4 | 07:L42, L115, L176; 12:L6 |
| sharp / plummets / stark / pronounced / significant | 8 | 08:L49 "sharp reduction" (14.3 → 7.1); 08:L57 "plummets" (**no number given anywhere**, see U37); 09:L68 "stark contrast"; 09:L94 "significant dispersion" (8/18) |

### G9 Abstract and conclusion
- **Abstract: 175 words**, within the 150–200 target. It has no citations. It contains inline math (`$n\mathrm{AP}_{50}$`, `$\pm$`), which is notation rather than equations and will be kept. Two of its five sentences run past 35 words (56 and 41). It already states a limitation; it is accurate but phrased abstractly ("context domain gap… hardware pipelining beyond sequential single-GPU throughput").
- **Conclusion: 257 words in 8 sentences**, averaging 32.1 words, the highest of any section. It repeats seven numbers from Results. It states what was not shown only once ("pending empirical field validation"). It contains "resolves rare packaging anomaly detection without costly retraining", which overclaims because the method fine-tunes 48.63 M parameters, and "actionable blueprint".

### G10 Captions
There are 17 figure captions and 13 table captions. Several figure captions run long: 04:L32 (76 words), L11 (60), L247 (59), 09:L103 (58), 08:L45 (55), 04:L216, 09:L90 (50 each). Some captions also make interpretive claims:
- 04:L82 ("introduces a minor domain gap")
- 04:L185 ("ensuring that distillation gradients anchor base packaging features")
- 04:L216 ("preventing subtle packaging anomalies from being absorbed")
- 04:L269 ("preventing catastrophic forgetting")
- 07:L79 ("plateaus severely… by balancing plasticity and base retention")
- 09:L90 ("conservative thresholding to eliminate defect escapes")

Table captions use title case ("Comprehensive Detection Performance Matrix", "Granular Per-Seed Performance Evaluation"). Whether the class expects title case for table captions needs checking against `ws-ijprai.tex` before any change.

### G11 Terminology: see §5.

### Journal style (Rule 6)
- **British spelling: 2.** "formalised" (03:L37) and "licence" (05:L121). "licence" also appears in the Data Availability Statement, which is protected and will stay unchanged.
- **Integers ten and below written as digits in prose: 42.** Examples: "every 5 epochs", "patience of 6", "2 dedicated CPU worker threads", "4 missed no-cap", "8 missed, 2 misclassified", "3 seeds", "Seed 0". "Stage 1/2", "Phase 0–6", "Seed 0–2", "Row 1–4" and quantities with units stay as digits, since they are labels or measurements.
- **Cross-references.** All 38 figure references use `Figure~\ref`. The brief asks for "Fig." consistently. I propose `Fig.~\ref{}` mid-sentence and "Figure~\ref{}" only when the reference starts a sentence, which is the usual World Scientific practice. `Table~`, `Section~` and `Algorithm~` are already consistent. Equations are never cited by number; the template's form is `Eq.~(\ref{})`.
- **Abbreviations used before they are defined, or never defined:**
  - "RPNs" first appears at 01:L10 but is defined at 03:L29 and again at 04:L15.
  - "RoI" first appears at 02:L12 but is defined at 04:L15.
  - Defined more than once: "TFA" (abs, 01:L15, 02:L8, 04:L6), "FPN" (01:L6, 04:L15, 06:L6) and "FSOD" (01:L8, 02:L12).
  - Never defined: BPM, PLC, TTA, NMS, p95.
- **Seed spacing.** "Seed 0" appears 9 times and "Seed~0" 6 times.
- **Foreign phrases.** Only "et al." appears, and it is not italicized, which follows the class convention. Nothing to change.

## 2. Repetition map

### 2.1 Results restated across sections

| Finding | Full statement belongs in | Restated at | Proposed handling |
|---|---|---|---|
| Extreme R-CNN nAP50 92.4 ± 2.4, FNR 7.1 ± 3.6 (3.6 on Seed 0), bAP50 97.1 ± 1.5 | 07:L40–42 | abs; 03:L37; 04:L324 (Fig. 10 walkthrough); 07:L79 (caption), L83; 08:L45 (caption), L49, L63; 09:L68; 12:L6. **FNR 7.1 appears 10 times** | Keep in Results and Ablation (where it is the V4 row). One sentence in the abstract and one in the conclusion. Remove the copies in 03:L37 and 04:L324. |
| TFA misses 17.9% of defects (5/28 on each seed) | 07:L42 | 03:L37; 04:L23, L92, L324; 08:L49, L54, L60; 09:L68 (again with 4 no-cap + 1 crumbled). 9 occurrences | Keep in 07:L42 and the Ablation V0 row. In 04:L23, point to Section 7 without the number or keep it once. Remove from 03:L37 and 04:L324. |
| Sequential 3-frame inference = 3 × 46.8 = 140.4 ms > 100 ms | 10:L36 | 04:L326; **10:L40 repeats 10:L36 almost word for word**; abs; 12:L8 | Keep in 10:L36. Cut the copy at 10:L40 and shorten 04:L326 to a pointer. |
| no-cap box 117 × 50 px, 22.8% under 32 px | 05:L72 / Table 3 | 01:L10; 04:L64; 09:L71 | Keep in the 01:L10 motivation and in 05:L72. Change 04:L64 and 09:L71 to point to Table 3. |
| not-crumbled recall 8/18 (44.4%), 8 missed, 2 as crumbled | 09:L68 | **09:L94 repeats the same breakdown**; 09:L90 (caption); 11:L4; 12:L6 | Keep in 09:L68. Shorten 09:L94 to a cross-reference. Keep one sentence in Limitations and one in the conclusion. |
| Synthesis alone: nAP50 84.2 → 82.6, FNR 17.9 → 16.7 | 08:L54 | abs; 04:L82 (caption); **04:L92** (also written as 0.842 → 0.826, a format inconsistency); 11:L4; 12:L8 | Keep in 08:L54. Point to it from 04:L92. One clause in the abstract and conclusion. |
| Lifecycle: 681 frames, 20 epochs, teacher bAP 97.1, gate FNR ≤ 10%, baseline 17.9% | Fig. 10 / 04:L324 | **03:L37 is a full duplicate of 04:L324** | Cut 03:L37 to one sentence pointing to Fig. 10. |
| Multi-frame 2-of-3 consensus is proposed and not validated | 10:L40 | 04:L326; 10:L52; 11:L4; 12:L8 | Keep 10:L40 and the Limitations item. Shorten the rest. |
| TFA V0 freezing configuration (30,744 parameters) | 04:L162 | 04:L21; 06:L43; 08:L8 | Keep 04:L162 and 08:L8, which defines V0. Make 04:L21 brief. |
| Baselines not run on external datasets | 07:L150 | **07:L176 says it again**; 11:L4 | Keep once in 07:L150 and in Limitations. |
| Seed-0 single miss (1/28, 3.57%) | 07:L42 | 07:L144; 09:L68 | Keep in 07:L42 and 09:L68 (confusion-matrix context). Shorten 07:L144. |
| Main comparison numbers (74.8–77.2, 79.4, 67.2) | 07:L40 | 12:L6 | Conclusion keeps one sentence of comparison. |

### 2.2 Justifications restated
- **Decoupled heads.** The argument that classification needs translation invariance and regression needs translation covariance is made three times: 04:L40, L96 and L167. L167 also repeats L165's gradient-isolation description.
- **Base-gated hint distillation.** The rationale appears in 04:L185 (caption), L189 (walkthrough), L196 and L198. The core argument in L198 is good and will be kept; the other three repeat it.
- **Catastrophic forgetting as motivation.** It appears in 01:L6 and L12, 03:L34, 04:L23, L27, L171 and L264, and again in Sections 07 and 12.
- **Background/context memorization.** It appears in 04:L68 and L92, and again in 08:L54.
- **λd = 10.0, λt = 0.5, m = 0.3.** These values appear in more than 15 places across prose and captions (01:L20; 04:L32, L36, L58, L59, L198, L247, L251, L258, L273, L324; 08:L14, L16). Hard Rule 1 keeps every number, so these will only be removed where a duplicate recap drops a whole clause. Each such case will be listed in the verification report.
- **The 0.1× learning rate.** It appears in 04:L38, L60, L165, L247, L260 and L273, and in 06:L18–22.
- **"Industrial operators accept over-rejection."** This appears at 09:L68, L94 and L107. See U39.

### 2.3 Figure walkthroughs that repeat their own labels
These are listed in §1 G3(a). The worst cases are:
- 04:L36 (Fig. 2, 218 words, names 15 bold boxes)
- 04:L324 (Fig. 10, 172 words, names Phase 0–6)
- 09:L98 (Fig. 15, repeats the caption's colour legend)
- 04:L44 + L53 + L55–61 (Fig. 3 introduced twice before the C1–C7 list)

## 3. Sentence-length profile

| Section | Sentences | Words | Mean | Median | Max | > 35 words |
|---|---|---|---|---|---|---|
| Abstract | 5 | 175 | 35.0 | 31 | 56 | 2 |
| 1 Introduction | 40 | 774 | 19.4 | 17 | 47 | 4 |
| 2 Related Work | 38 | 717 | 18.9 | 16 | 60 | 3 |
| 3 Problem Formulation | 35 | 786 | 22.5 | 23 | 49 | 2 |
| 4 Methodology | 193 | 4,434 | 23.0 | 23 | 69 | 26 |
| 5 Dataset | 49 | 1,001 | 20.4 | 19 | 36 | 1 |
| 6 Implementation | 37 | 726 | 19.6 | 18 | 36 | 2 |
| 7 Results | 59 | 1,356 | 23.0 | 21 | 66 | 8 |
| 8 Ablation | 41 | 865 | 21.1 | 21 | 55 | 5 |
| 9 Error Analysis | 37 | 943 | 25.5 | 24 | 120 | 5 |
| 10 Deployment | 28 | 479 | 17.1 | 16 | 46 | 2 |
| 11 Limitations | 8 | 227 | 28.4 | 28 | 40 | 2 |
| 12 Conclusion | 8 | 257 | 32.1 | 30 | 48 | 2 |
| **All** | **578** | **12,740** | **22.0** | **21** | **120** | **64** |

Word counts treat each inline math span as one token, so sentences with heavy notation are slightly undercounted.

### 15 longest sentences

| # | Words | Location | Opening |
|---|---|---|---|
| 1 | 120 | 09:L120 | "The overlay visualizations in Figure confirm three operational advantages…" ((i)–(iii) in one sentence) |
| 2 | 69 | 04:L324 | "In panel (b), Phase 3 pools balanced K=10 support shots…; Phase 4…; Phase 5…; Phase 6…" |
| 3 | 66 | 07:L42 | "Notably, the zero standard deviation for TFA FNR is an arithmetic consequence…" |
| 4 | 60 | 02:L34 | "Despite progress across these domains, a prominent gap persists: (i)…(ii)…(iii)…" |
| 5 | 57 | 07:L40 | "Extreme R-CNN achieves the highest novel category mean Average Precision…" |
| 6 | 57 | 04:L92 | "As demonstrated in our progressive ablation study…" |
| 7 | 56 | abs | "Evaluated on an industrial bottling dataset of 716 images…" |
| 8 | 56 | 04:L36 | "Rather than using a shared predictor, these regional features diverge…" |
| 9 | 55 | 08:L12 | "In this unfrozen baseline, all backbone residual stages…" |
| 10 | 54 | 07:L176 | "Extreme R-CNN achieves leading novel defect detection on External Dataset C…" |
| 11 | 53 | 04:L324 | "Panel (a) covers base pre-training and qualification: Phase 0…" |
| 12 | 51 | 04:L21 | "Under the conventional TFA protocol, training proceeds in two sequential phases…" |
| 13 | 50 | 04:L114 | "These regional representations diverge into two isolated computational pathways…" |
| 14 | 49 | 03:L23 | "Here, cap denotes a properly seated closure seal; label denotes…" (a definition list; may stay) |
| 15 | 48 | 12:L8 | "Ablations confirmed that while Siamese metric learning enhances class separation…" |

## 4. Overclaim list

Only the brief's listed words are counted, plus a few close relatives.

| Word | n | Locations and context | Proposed handling |
|---|---|---|---|
| state-of-the-art | 0 | none | none |
| first | 1 | 01:L21 "providing the **first** cross-paradigm comparison on this industrial task". The other "first" hits are ordinal (04:L36 "is first processed"; 11:L4 "First,"). | Remove the priority claim (it cannot be verified) or ask the authors for the literature search that supports it. |
| never (priority) | 2 | 01:L15 "the framework has **never** been examined on industrial container quality control"; 02:L34 "has **never** been adapted or validated" | "to our knowledge, has not been evaluated on…" |
| rigorous(ly) | 5 | 03:L29 "following rigorous FSOD standards"; 04:L44 "transparent, rigorous, and verifiable architectural traceability"; 04:L264 "a rigorous two-stage training… protocol"; 06:L34 "To ensure rigorous, unbiased evaluation"; 08:L6 "To rigorously isolate" | Delete. Say what the protocol does. |
| pristine | 11 | see G1 | Use one neutral term, "defect-free" (see §5). In 04:L86, "pristine zero-padded canvas" becomes "an all-zero canvas". |
| guarantee(s/ing) | 5 | 03:L65 "This evaluation suite guarantees that models are assessed…"; 04:L220 "guaranteeing D_an > D_ap + m"; 04:L264 "the architecture guarantees that common packaging features are fully stabilized"; 04:L311 "guarantees verifiable production robustness against catastrophic forgetting"; 05:L84 "guarantees that the model receives exactly 10 instances" | Keep 05:L84's sense as "so the model receives". 04:L220: the triplet loss *penalizes* violations and guarantees nothing, so "encourages". Remove 04:L264, 04:L311 and 03:L65. |
| eliminate(s) | 6 | 02:L20 cosine "eliminate scale variance"; 04:L223 "To eliminate magnitude bias"; 04:L326 consensus "designed to eliminate spurious optical false alarms"; 09:L90 caption "conservative thresholding to eliminate defect escapes" (escapes were not eliminated: 1/28 remains); 10:L8 LEDs "to eliminate ambient noise"; 10:L52 "proposed to eliminate transient false alarms" | Use "remove the dependence on" for the cosine claims (02:L20, 04:L223), "reduce" for the consensus and LED claims (04:L326, 10:L8, 10:L52), and drop the claim in 09:L90. |
| markedly, transformative, outstanding, perfect | 0 | none | none |
| strict / strictly | 19 | For example: 03:L29 "strictly expunged"; 04:L64 "remains strictly controlled" (FAR was never measured, see U21); 04:L220 "strictly outside"; 04:L228 "depend strictly on angular… alignment"; 05:L13 "strict few-shot evaluation protocol"; 06:L39 "strictly unpolluted"; 09:L98 "strictly verified" | Keep only where it means exactly (04:L228 is true by construction). Delete as an intensifier elsewhere. |
| near-zero | 3 | 01:L4 (an industry requirement; fine if softened); 09:L68 "establishing a near-zero defect escape rate" (1/28 on one seed; the mean is 7.1%); 09:L94 "prioritizing near-zero defect escapes" | Give the measured rate. |
| optimal | 3 | 04:L258 "the optimal empirical weighting hyperparameters identified through systematic validation grid search"; 04:L264 "establishing an optimal balance"; 06:L37 "The optimal operating threshold" (fine: argmax of F1) | 04:L258: "selected on the validation split" (see U18). Remove 04:L264. |
| consistently | 3 | 07:L40 "consistently outperforms the evaluated comparative architectures" (Extreme R-CNN's nAP50 of 0.924 is below Full-Data FRCNN's 0.952, and baselines have no per-seed comparison); 07:L42 (TFA missed 5 on each seed: factual, keep); 07:L144 "consistently exceeding 90%" (Seed 1 no-cap = 88.4%; the per-seed nAP50 needs checking against Table 9) | Soften 07:L40. Check 07:L144 against Table 9. |
| genuine | 1 | 05:L78 "all reported test numbers represent genuine out-of-distribution visual generalization" (the test frames come from the same dataset and line; the leakage audit rules out near-duplicates, not distribution shift) | "…are not inflated by near-duplicate frames" |
| leading / robust / industrial-grade | 10 | 07:L42, L115, L176 ("robust cross-dataset generalizability", "confirming the efficacy"); 08:L49 "industrial-grade minimum of 3.6%"; 12:L6 "leading defect-escape prevention" | Calibrate to the measured comparison. |

## 5. Terminology inconsistencies

These go to `GLOSSARY.md` once approved. Proposed choices are in **bold**.

| Concept | Variants found (count) | Proposal |
|---|---|---|
| few-shot | "few-shot" × 52; no "few shot" | **few-shot** (already consistent) |
| missing-cap class | `\textit{no-cap}` × 24; also "missing closure(s)", "closure anomalies", "missing closure threads", "unsealed neck", "missing cap closures" | Class name **\textit{no-cap}**. Descriptive phrase **"missing cap"**, used sparingly. "Missing closure threads" (04:L23, L231) is technically odd (threads are on the neck), so I will ask the authors (Q). |
| not-crumbled class | `\textit{not-crumbled}` in most places; plain "not-crumbled" at 11:L4 and 12:L6 | **\textit{not-crumbled}** everywhere |
| The model | "Extreme R-CNN" × 69; "proposed Extreme R-CNN" × 7; "our adaptation" × 7 (C1–C7 list); "the architecture" × 4; "the framework" × 2; "our industrial Extreme R-CNN adaptation", "the proposed framework", "the proposed approach" | **Extreme R-CNN** for our adapted model in all results text. **"the original Extreme R-CNN~\citep{zhang2024extreme}"** when the original method is meant. **"our adaptation"** only where the contrast with the original matters (C1–C7). |
| Teacher/student | "Teacher" × 13, "teacher" × 10, "Student" × 10, "student" × 11 | Lowercase **teacher / student** in prose. Keep the capitalized bold labels inside figure walkthroughs only if those walkthroughs survive. |
| Defect false negative rate | `\mathrm{FNR}_{\mathrm{defects}}` × 6, `\mathrm{FNR}_{\mathrm{def}}` × 6 (also in tables and Fig. 10), bare "FNR" × 3 | Equation (03:L54) and table headers use different subscripts, and table cells are protected. Proposal: keep `FNR_defects` in the equation and use **`\mathrm{FNR}_{\mathrm{def}}`** in prose, matching the tables, with one sentence at 03:L54 saying that FNR_def abbreviates it. Changing math in prose: math environments are frozen, but inline `$...$` in prose is not a math environment. **Needs your decision** (Question 2). |
| Novel AP | `n\mathrm{AP}_{50}` × 17; "novel category mean Average Precision" × 3; "novel mAP50" × 3 (07:L83, 08:L57, 12:L6); "novel accuracy" × 2; "novel AP" × 2 | **$n\mathrm{AP}_{50}$** after the first definition. "novel mAP50" is a misnomer (mAP is defined as the weighted mean of both groups in Table 6). |
| Base AP | `b\mathrm{AP}_{50}`, "base class accuracy", "base accuracy" | **$b\mathrm{AP}_{50}$**. "accuracy" is misleading because AP is not accuracy (09:L68 makes this point itself). |
| Hint distillation | "hint distillation" × 12; "masked hint distillation" × 4; "masked feature hint distillation" × 3; "feature-level hint distillation" × 3; "feature hint distillation" × 3; "base-gated hint distillation" × 3; "multi-scale hint distillation" × 2; "intermediate feature distillation"; "base-gated feature hint distillation"; "hint KD" (table note) | First use: **"base-gated feature hint distillation"**. After that: **"hint distillation"**. "Masked" and "base-gated" mean the same thing here (the 1_base gate), so pick one: **base-gated**. Table cells with "Masked Hint Distillation" are protected and stay. |
| Triplet loss | 20 variants, including "Siamese cosine triplet loss", "semi-hard cosine triplet metric loss", "Siamese metric regularization", "metric triplet learning", "Siamese metric objective" | First use: **"cosine triplet loss with semi-hard negative mining"**. After that: **"triplet loss"**. "Siamese" appears in the original paper's terminology. Ask the authors whether they want to keep "Siamese" (Q). |
| Synthesis canvas | "zero-padded canvas" × 7; "neutral canvas" × 2; "black canvases"; "pure black" | **zero-padded canvas** |
| Defect-free objects | "pristine" × 11, "intact" × 6, "compliant" × 6, "undamaged" × 2, "defect-free", "nominal", "structurally sound" | **defect-free** for containers. **intact** for components (cap, label) where it reads better. Drop "pristine". |
| Primary dataset | "Primary Dataset" × 2, "primary dataset" × 4, "primary industrial/bottling/container …", "industrial bottling corpus", "Universal Bottling Corpus" (a Fig. 11 label), "benchmark corpus" | **"the primary dataset"** in prose ("Primary Dataset" stays in the protected table cells and Data Availability). |
| Heads | "TwoMLP" × 7, "two-layer MLP"/"two-layer multi-layer perceptron", "Conv-4" × 3, "Conv-4 BN" × 2, "four-layer convolutional" × 5 | Define once at 04:L114: "a two-layer MLP (TwoMLP) classification head and a four-layer convolutional regression head with batch normalization (Conv-4 BN)". Use **TwoMLP / Conv-4 BN** after that. |
| Seeds | "Seed 0" × 9, "Seed~0" × 6 | **Seed~0** |
| Percentage points | "reduces defect false negatives by 1.2%" (04:L92, actually 1.2 pp); "4.2 percentage points", "11.2 percentage points", "25 percentage points" | Use **"percentage points (pp)"** for differences. 04:L92 then reads "1.2 pp". The number is unchanged; only the unit word is corrected. |
| Fraction vs percent | 04:L92 writes "0.842 to 0.826"; 08:L54 writes "84.2% to 82.6%"; 07:L176 uses decimals throughout | Prose uses **percent** (as in Sections 7 and 8); tables use fractions. Converting 0.842 to 84.2% changes how the number is written but not its value. **Needs your decision** (Question 2), because the integrity check compares the numbers as written. |

## 6. Statements without cited or measured support

Each item will go to `AUTHOR_QUESTIONS.md` (A) or `WRITING_FLAGS.md` (F) during rewriting. Items marked **⚠** are content problems, such as contradictions or mismatches with the tables or with project files, not just wording. Under Hard Rule 1 I will not fix them myself; they need your decision.

### Industry practice and operational claims
- **U1** 01:L4: unsealed containers cause "potential pneumatic jamming of downstream machinery". There is no citation; the nearby citations cover throughput (zhou2019) and pallet collapse (czimmermann2020). (A)
- **U2** 01:L6: annotation is "economically prohibitive and disrupts live production", and lines "frequently introduce new container geometries". No support. (A)
- **U3** 04:L23, also 03:L37 and 04:L324: "the required 10% industrial safety threshold". The source of the 10% FNR threshold is not given. Is it a standard, a partner requirement, or the authors' own choice? (A)
- **U4** 04:L171: "hundreds of compliant products will be erroneously ejected". No measurement. (A/soften)
- **U5** 09:L68: "an escape rate of 17.9% would allow hundreds of unsealed containers into the commercial supply chain daily". This extrapolates from 28 test defects to line volume without an assumed defect prevalence. (soften or give the arithmetic, A)
- **U6** 09:L68: over-rejection is "a trade-off that industrial operators generally accept, since the cost of re-routing a good container is negligible". This is the example given in the brief. No support. 09:L94 and L107 repeat it ("deliberate bias", "minor secondary manual audit"). (A)
- **U7** 04:L326 and 10:L8: dust, condensation and reflections as causes of false alarms; pulsed LEDs "eliminate ambient noise"; a "target operational false alarm rate below 0.5%". The 0.5% target has no source. (A)
- **U8** 10:L6: "Commercial conveyors transport containers at 1.5–2.5 m/s (600–1,000 BPM)". zhou2019 is cited at the start of the paragraph; I need to confirm it supports these figures. (A)
- **U9** 05:L117: competing benchmarks don't meet "strict 100 ms conveyor cycle windows". The dataset itself does not establish a 100 ms window. (soften)

### Causal explanations that no experiment isolates
- **U10** 01:L10: "Standard RPNs… fail to generate candidate anchors for subtle closure anomalies". This was not measured; no proposal-recall analysis is reported. (soften)
- **U11** 01:L11: "Standard cross-entropy objectives collapse decision boundaries under scarce support data". (soften or cite)
- **U12** 02:L8: episodic methods "exhibited instability when scaled to complex spatial tasks". No citation. (A)
- **U13** 02:L30 and 07:L42: YOLO models "lack decoupled RoI mechanisms…, making them susceptible to overfitting" and "leading to severe proposal suppression". Proposal suppression was not measured. (soften)
- **U14** 02:L26: "Whole-image reconstruction methods fail to localize co-occurring anomalies". No citation. (A)
- **U15** 03:L34: "training solely upon novel instances triggers catastrophic representational drift". Stated as fact, with no citation or experiment. (cite TFA or soften)
- **U16** 04:L40, L96, L167: decoupled heads "ensure orthogonal gradient propagation and sharp categorical boundaries" and "prevent the severe localization degradation observed in unified-head baselines". **No ablation isolates the decoupled heads.** V2 adds unfreezing with the heads already decoupled, so this phrasing overstates. (soften; F)
- **U17** 04:L68, L92: background memorization to conveyor segments; "detection performance collapses"; synthesis gives "strong regularizing gradients". Not measured. (soften)
- **U18 ⚠** 04:L258: λd = 10.0 and λt = 0.5 are "the optimal empirical weighting hyperparameters identified through systematic validation grid search". There are three problems:
  - no grid is reported;
  - the validation split is 10 images;
  - 11:L4 lists "tuning margin m ∈ [0.1, 0.5] and distillation weight λd ∈ [1.0, 20.0]" as **future work**, which contradicts a completed grid search. (F, A)
- **U19** 04:L202: base weights "develop significantly larger ℓ2-norms than novel weights". Not measured in this work. (cite or soften)
- **U20** 04:L238, L242: semi-hard mining "accelerate[s] cluster separation without… gradient instability"; uncoordinated weighting causes "clipped defect boxes". Not measured. (soften)
- **U21 ⚠** 04:L64: hint distillation and staging ensure "false rejection of compliant containers remains strictly controlled". FAR_img is defined in Section 3 but **never reported**; 11:L4 confirms this. 09:L68 also reports 44.4% not-crumbled recall. (F)
- **U22** 04:L264, L311: staging "guarantees that common packaging features are fully stabilized"; checkpoint logging "guarantees verifiable production robustness". (remove)
- **U23 ⚠** 04:L311 vs 06:L14/L24: early stopping is described as monitoring "validation novel AP" (04:L311) and "validation mAP50" (06:L24; 06:L14 for Stage 1), and checkpointing as "the joint harmonic mean of base retention and novel detection accuracy" (04:L311). These criteria differ. Which is correct? (A)
- **U24** 05:L72: the downsampling arithmetic "explains why unguided sample synthesis exhibits high risk on micro-scale closure defects". The arithmetic is sound; the causal link is a hypothesis. (soften)
- **U25** 07:L83: hint distillation, cosine classification and triplet loss "effectively break the trade-off". Extreme R-CNN was run only at K = 10, so there is no trajectory to compare. (soften)
- **U26** 07:L115: "The combination of instance synthesis and cosine triplet separation enables…" But Ablation V1 shows that synthesis alone *lowers* nAP50. (soften)
- **U27** 07:L116: "demonstrating that hint distillation preserves fine packaging fixtures". The per-class numbers are from V4 only, and V0 (no distillation, frozen) already reaches bAP50 95.2. (soften)
- **U28** 07:L144: "confirms that Siamese metric regularization prevents extreme collapse". A 2.4% standard deviation over three seeds does not isolate the triplet term. (soften)
- **U29** 08:L54: synthesis "forces the detector to learn rotation- and translation-invariant deformities". The listed perturbations (04:L86, 06:L30) include no rotation. (A)
- **U30** 08:L57: "low-level edge filters drift toward the idiosyncratic background textures of the support set"; "This control validates…". Filter drift was not measured. (soften)
- **U31** 08:L63: the triplet margin "prevents marginal candidate proposals from being absorbed into… base clusters". This is a plausible mechanism, not an isolated one. (soften)
- **U32** 09:L71: "the RPN assigns low sensitivity to micro-scale features"; synthesis and triplet loss "force high discriminative weight on the absence of the cap flange". Not measured. (soften)
- **U33** 09:L94, L120: "demonstrating that metric triplet separation successfully prevents…"; "confirming that multi-scale hint distillation prevents catastrophic feature drift". These conclusions are drawn from one seed's confusion matrix and four qualitative images. (soften)
- **U34** 11:L4: no-cap variance is "due to reflection artifacts in small 20–30 pixel crops". Not shown. (A)
- **U35** 12:L6: "masked hint distillation prevents catastrophic forgetting, preserving 97.1%". 97.1 is the V4 value with triplet loss added; V3, with distillation only, has 95.8. (soften)

### Contradictions and mismatches (⚠, flag only)
- **U36 ⚠** 07:L83: "beyond K=5, … base class accuracy collapsing from 78.5% down to 58.6%". In Table 7, 78.5 is the **K=1** value. K=5 is 61.9 and K=10 is 58.6.
- **U37 ⚠** 08:L57: "closure defect detection plummets". No per-class ablation number exists in the text or in Table 11.
- **U38 ⚠** 07:L150 vs 07:L173 (table note): the text says external datasets were evaluated "K=10, 3 seeds"; the note says "without multi-seed sampling". Also, `dataset_sources.md` describes External Dataset A as used for "**zero-shot** domain transfer evaluation (K=0)", while the paper says K=10 target adaptation.
- **U39 ⚠** 09:L94 calls not-crumbled dispersion a "deliberate bias" and an "aggressive defect-catching operational stance". But 06:L37 says γ_conf was chosen to **maximize macro-F1** on novel classes, so the threshold was not deliberately set conservative. The explanation for 44.4% recall is therefore unsupported.
- **U40 ⚠** 09:L107, Row 1: Faster R-CNN's FP = 44,429 px is called "pervasive", while Extreme R-CNN "achieves effective background suppression" with FP = 74,131 px, which is larger.
- **U41 ⚠** 04:L315 calls for "deterministic sub-50 ms inference latency", but the measured p95 is 52.4 ms (10:L36).
- **U42 ⚠** 10:L33 (table note) says latency was measured with "PyTorch 2.12 / TensorRT"; 10:L36, L40 and 04:L326 present TensorRT as a *future* acceleration. 06:L43 says "an NVIDIA Tesla GPU"; 10:L12 says "an NVIDIA GPU workstation"; Declarations say Colab/Kaggle T4.
- **U43 ⚠** 06:L43: "PyTorch 2.12.0, Torchvision 0.17.0". torchvision 0.17 pairs with PyTorch 2.2, so one of the versions is probably wrong.
- **U44 ⚠** 06:L14: RFS "yielding empirical repeat multipliers of 1.00× for label, cap and not-crumbled". RFS therefore had no effect. That is worth stating plainly, or the authors may have intended different numbers.
- **U45 ⚠** 06:L8 contains a visible placeholder in the compiled PDF: `\texttt{\textbackslash todo\{RERUN: ImageNet-only pre-training\}}`. `\texttt{}` content is protected, so I will not touch it. It must be resolved before submission.
- **U46 ⚠ Dataset provenance.** 05:L6 says the dataset was "collected along a high-speed conveyor testbed under controlled factory illumination". 03:L6 mentions "fixed industrial line-scan or high-speed area cameras", and the Acknowledgment thanks laboratory staff for "access to the high-speed conveyor testbed". But `dataset_sources.md` identifies the primary dataset as the public Roboflow Universe "Bottle Defect Detection Dataset" (CC BY 4.0, community contributors), and the Data Availability statement calls it publicly accessible under CC BY 4.0. If the authors did not capture these images, 05:L6 and 03:L6 describe acquisition conditions the paper cannot vouch for. **This is the most serious issue found.** I will not rewrite it into something either stronger or weaker without your answer.
- **U47 ⚠** 01:L10 says crumbled regions cover "45–60% of the image area"; 05:L72 and Table 3 give a median of 61.1%.
- **U48 ⚠** Intro and Related Work call the YOLO baselines "fully supervised" (01:L21, 02:L34), while Table 6 lists them as "Limited Data". Which regime was used?
- **U49** 05:L76: the general claim about temporal near-duplicate leakage is cited to czimmermann2020visual, a survey of visual inspection. Please confirm the citation supports this claim. 02:L12 cites carion2020detr (DETR) for FSOD-specific challenges; same question.
- **U50** 04:L36 and the Fig. 2 caption (04:L32) use C1–C7, while the Fig. 2 text says C1–C5 and C7 appear in the figure and C6 is elsewhere. Minor; I will make the caption match the text if you confirm.
- **U51** 07:L176: External Dataset C's nAP (0.898) is almost equal to its nAP50 (0.910). On the primary dataset the gap is 0.678 vs 0.924. That may be correct with N = 4 test images, but the authors should check it.

## 7. Plan for Step 1 (pending approval)
- Order: Abstract → 1 → 2 → 3 → 4 → 5/6 → 7 → 8 → 9 → 10 → 11 → 12 → captions. I stop after each section with the diff, the three main changes, word counts and any new AUTHOR_QUESTIONS.
- **Protected and never edited:** all of `13_declarations.tex`; the ORCID section; the biographies; the bibliography; all `equation`/`align` environments; table bodies and `\tablenote`s (I will ask before touching a tablenote, since notes are prose but sit inside tables); TikZ; `algorithmic`; every `\texttt{}`.
- After each section, a verification script compares the multiset of numbers, `\cite`, `\ref` and `\label` keys against the original, hashes the protected blocks, recompiles with Tectonic and compares numbering against `rewrite_tools/baseline_labels.txt`.

## Decisions needed before I start
1. **Paths and versioning.** Is the working copy at `manuscript/main_ijprai_rewritten.tex` + `manuscript/sections_rewritten/` acceptable? Should I `git init` in `manuscript/` or use file snapshots?
2. **Notation in prose.** May I (a) standardize inline-prose `FNR_defects`/`FNR_def` to one form, and (b) write 04:L92's "0.842 → 0.826" as "84.2% → 82.6%" to match Section 8? Both change how a number or symbol is written, not its value. Otherwise I will leave them and log them.
3. **Table notes and captions.** `\tablenote{}` text is prose inside tables. Should I treat it as protected (my default) or as a caption, which allows light edits?
4. **Content flags.** U36–U48 contradict the tables or the project files. My default is to leave the original claim wording as it is, apart from removing intensifiers, and log each item for you. Or do you want to answer some of them now, especially **U46 (dataset provenance)**, U38 (external-dataset seeds and K) and U18 (grid search)?
