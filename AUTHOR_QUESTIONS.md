# Author questions

Gaps where the manuscript needs the authors' own information. Each one gives the location, the question, and what the text does in the meantime.

## Open

**Q1 (06:L8, visible TODO).** The PDF shows `\todo{RERUN: ImageNet-only pre-training}` in the representation-leakage disclosure. Will the ImageNet-only run be added, or should the sentence say it is future work? *Text left unchanged; `\texttt{}` content is protected.*

**Q2 (item 4e: software versions and TensorRT).** Author values: PyTorch 2.11.0, Torchvision 0.26.0, CUDA 12.8 (cu128 build), NVIDIA Tesla T4. Still needed:
- (a) or (b): did these values come from the runtime that produced the reported results (a), or from a later session (b)? If (b), the text will read "PyTorch 2.11.0 and Torchvision 0.26.0 (Google Colab runtime, [month year])".
- TensorRT: was it used for the Table 13 speed measurements (yes/no; if yes, which version)?

The before/after list of every affected location is in REWRITE_CHANGELOG ("Version proposals"). *Nothing applied until approval.*

**Q3 (09:L107, Row 1).** The Row 1 false alarm is a *crumbled* prediction with confidence 0.57, but the operating threshold is γ* = 0.60. Was Fig. 15 drawn with a lower display threshold, or is one value wrong?

**Q8 (03:L23, 04:L23, 04:L231, class wording).** *no-cap* is described as "missing closure threads". Threads are on the bottle neck, so the defect is presumably a missing cap rather than missing threads. Please confirm the wording. *Unchanged.*

**OT1 (triplet-loss wording, frozen by author decision, 2026-11-09).** Do not change any wording, Algorithm 1 content, the Table 11 label, or figure labels about the triplet loss or its mining until the authors resolve this. Q4 is unapplied; Q6 is dropped. Sentences involved (file:line in `sections_rewritten/`):
- 01: L15, L22
- 02: L14 (Extreme R-CNN description), L20 (FaceNet triplet loss). L6 (Koch Siamese networks) is not about our loss.
- 03: L37
- 04: L27, L32 (Fig. 2 caption), L36, L40, L58, L64, L92, L110 (Fig. 5 caption), L114, L122, L165, L200–L217 (subsection text and Fig. 7 with captions), L220, L230–L238, L242, L247 (Fig. 8 caption), L251, L258, L278 (Algorithm 1 caption), L296–L303 (Algorithm 1 body)
- 05: L143
- 07: L71 (Table 7 note), L83, L115, L144
- 08: L12, L14, L16, L36 (Table 11 cell), L45 (Fig. 13 caption), L62–L63
- 09: L71, L94
- 12: L4, L8

In sections not yet rewritten, these sentences will be kept verbatim apart from hype words *outside* the triplet description, unless you say otherwise.

**OT2 ("Siamese" in the original paper).** A third-party summary suggests that Zhang et al. (2024) use the word "Siamese". The authors will confirm from the original text. Until then, the triplet-loss naming stays as written.

**C1–C8 (descriptions of cited works).** Round 5: C1, C2, C4, C5, C6 and C7 applied, author verification pending (sources in WRITING_FLAGS). C3 and C8 are open, see below.

## Answered
- **Q4** (2026-11-09): decision recorded, application frozen (see OT1).
- **Q5** (2026-11-09): λ_d / λ_t only. Applied at 01:L20 and 04:L258 (commit `2501131`).
- **Q6**: dropped by author decision (2026-11-09).
- **Q7** (2026-11-09): approved. Applied in the 06:L28 equation, values unchanged.

## Added in round 5

**C3 (02:L12, DETR citation).** `carion2020detr` (DETR) is a general transformer detector, not a few-shot detector. The citation for FSOD-specific challenges may need replacing with a few-shot detection source. *Sentence and citation unchanged; `.bib` not edited.*

**C8 (Zhang, Jain, Zhou).** The authors will check zhang2024extreme ("hint distillation … on base-class images only", 02:L18), jain2022synthetic ("synthetic perturbation and controlled composite rendering prevent overfitting on surface defects", 02:L18) and zhou2019bottle (vibration, reflections, speed, 02:L26). **Note:** Zhou et al. (2019) is about glass-bottle-bottom inspection. It is also cited in the Introduction (01:L4) for the throughput of 30,000–60,000 containers per hour, and in Section 10 (10:L6) for conveyor speeds. Please verify that it supports those sentences. *No edits.*

**Still waiting for author input:** Q2/V1 (runtime provenance a/b), V3 (TensorRT found/not found), Q8 (meaning of *no-cap*). Q8 locations, to be drafted once the meaning is given: 03:L23, 04:L23, 04:L64, 05:L117. 04:L231 is in a frozen triplet sentence (OT1), so it will be listed but not changed unless you say so.

## Added in the final pass

**Q9 (07:L116, per-class base AP).** The text says 97.8% cap, 96.5% label, 97.0% not-crumbled, but Table 8 gives 0.962 / 0.974 / 0.978 (WRITING_FLAGS F1). Which is correct? *Numbers unchanged.*

**Q10 (Table 5 note vs Table 10).** External Dataset D is said to have "zero base categories", yet Table 10 reports bAP50 = 0.923 for it (F2). *Unchanged.*

**Q11 (04:L196–L198, base gate).** The gate fires on any image with at least one base annotation. Do defect images in the training split also contain base boxes? If so, the "teacher would penalize the student for learning defect representations" rationale may not describe what the gate does (F3). *Unchanged.*

**Q12 (U16b split).** Not answered in round 6. The decoupled-head overclaims at 04:L40 and 04:L64 stay inside frozen triplet sentences.

**Q13 (optional, Limitations).** Do you want to add an explicit limitation on test-set size? For example: "the held-out test split has 25 images and 28 defect instances, so each missed defect changes FNR_defects by about 3.6 percentage points". All of these numbers are in the paper. Not added, because it would be a new statement.

**Still open:** Q1 (TODO), Q2/V1 and V3 (versions, TensorRT), Q3 (0.57 < 0.60), Q8 (no-cap wording), OT1/OT2 (triplet naming), C3/C8, U3, U18, U21, U23, U29, U37, U38, U44, U46, U49, U50, U51.

## Added in layout round 2 (2026-11-09)

**L1 (title length).** The title sets in three lines at the template's 10 pt bold, longer than the template suggests ("try not to use more than 3 lines"). The last keyword line falls onto page 2. Author decision 2026-11-09: leave as is for now; the title may be shortened later. *Unchanged.*

**L2 (running head and title-page names).** Open. The even-page running head reads "M. T. S. Mohammed, L. N. and S. V. George", and the title page lists "Mohammed Thameem Sulthan M", "Lingesh N", "Sam V George". Please give the names exactly as they should appear, in one form for both places. *Unchanged until then.*

## Added in the integrity-flags round (2026-11-11)

**I1 (similarity checker, flag 2 "Replaced characters").** Open. Flag 2 details from the checker (pages, count, characters). Not yet available. Until they are supplied, nothing in the text, math or fonts is changed for this flag. The three candidates are listed in `layout_rounds/round4_integrity_flags_2026-11-11/INTEGRITY_DIAGNOSIS.md`, section 3: Greek math tokens, the `ffi` ligature mapping, and the unmapped display operators. *Unchanged.*
