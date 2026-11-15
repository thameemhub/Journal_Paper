# Round 9 report: page-26 fix, script audit, `\todo`, Overleaf list

Date: 2026-11-15. Follows `ESCAPE_DAMAGE_LIST.md` in this folder, which you approved.

## 1. The fix

| | |
|---|---|
| File | `sections_rewritten/06_implementation_details.tex`, line 8 |
| Change | the tab character before `extit{bottle}` replaced by `\t`, giving `\textit{bottle}` |
| Size | the file grew from 5,879 to 5,880 bytes. No other byte changed (checked with a byte comparison) |
| Commits before | project `98f2d8d`, manuscript `35daaeb` |
| Commit after | manuscript `ac03a7d` |

### Rebuild (your point 1)

| Check | Tectonic PDF | pdfLaTeX PDF |
|---|---|---|
| Pages before / after | 48 / 48 | 48 / 48 |
| Label numbers and pages (98 labels) | unchanged | unchanged |
| First and last word of every page | unchanged, so no page break moved | unchanged |
| Position of every figure image | unchanged | unchanged |
| Pages whose rendering changed | page 26 only | page 26 only |
| Line breaks in the paragraph | unchanged | unchanged |

The paragraph has the same lines before and after. Only its third line differs: `extitbottle category (class index 39/44), so the early convolutional filters already en-` now reads `bottle category (class index 39/44), ...`, with *bottle* in italics. The line still ends at "en-". Renders: `png\p26_tectonic_before.png`, `png\p26_tectonic_after.png`, and the same two for pdfLaTeX. Raw output: `compare_after_fix.txt`.

The pdfLaTeX PDF to submit is now `main_ijprai_rewritten_pdflatex_2026-11-15_round9.pdf` in this folder. It replaces the one in the round 8 folder, which still has the typo.

### Value integrity (your point 2)

**PASS** (`integrity_after_R9fix.txt`). Tables 6-13 and Figs. 12-16 are byte-identical in the source, all 13 of them.

### PDF text scan after the fix (your point 3)

`scan_pdf_after.txt`.

| Fragment | pdfLaTeX PDF | Tectonic PDF |
|---|---|---|
| `extit` | **0** | **0** |
| `extbf`, `extrm`, `ewline`, `abular`, `ightarrow` and the other tails | 0 | 0 |
| Tab character | 0 | 0 |
| Other control characters | 0 | 8 on pages 17 and 27 |
| `\todo{RERUN: ImageNet-only pre-training}` | page 27 | page 27 |

The 8 control characters in the Tectonic PDF are the unmapped tall brackets of Eq. (15) and Eq. (20), the known class c of Flag 2. They are not escape damage, and the PDF you submit (pdfLaTeX) has none. The only thing that remains is the `\todo` text, which you told me to leave.

## 2. The cause, and the other scripts (your point 4)

`layout_tools/script_string_audit.py` reads every string literal of every helper script without running the script. Output: `script_string_audit.txt`. 73 scripts were read: 23 in `rewrite_tools\`, 43 in `layout_tools\`, 7 in the project root.

| Script | Finding |
|---|---|
| `rewrite_tools/sec06.py`, line 15 | **Cause of the page-26 damage.** The text contains `torchvision''s`. The two apostrophes end the raw string. What follows is an ordinary string, in which `\textit` becomes tab + `extit`. The same break also drops the apostrophe ("torchvisions"). The apostrophe is present in commit `6ae4b88`, so it was repaired before the commit; I did not find the repair step in `rewrite_tools\`. The tab was not noticed |
| `rewrite_tools/sec07.py`, line 44 | **Same break**, at `Student''s $t$`. The text after the break has no backslash, so no command was damaged. It did drop the apostrophe, and `rewrite_tools/sec07_fix.py` line 10 put it back ("Students" to "Student's"). The current source is correct |
| The other 21 scripts in `rewrite_tools\` | No doubled-apostrophe break, and no ordinary string in which a LaTeX command would turn into a control character. Their LaTeX text is in raw strings or has every backslash doubled |
| `layout_tools/mathflag_diagnose.py`, line 594 | Reported by the audit, but it is not damage: the string is the header row of a TSV file, where `\t` is meant to be a tab |

**Rule from now on.** `sec06.py` and `sec07.py` must not be run again as they are. I have not edited or deleted them, because they are the record of what was done. No rewrite script will be run again unless its replacement text is in raw strings with no apostrophe break, and after any such run the source scan (`escape_damage_scan.py`, `escape_damage_scan2.py`) is repeated before the commit. No manuscript edit was made for this point.

The outputs of all these scripts are covered by the source scan of this round, which found the one item and nothing else.

## 3. `\todo{RERUN: ImageNet-only pre-training}` (your item 3)

Left in the source. For your decision, the three places side by side, as they stand in the source.

| Place | Text |
|---|---|
| **Section 6.1, first paragraph** (page 26, `06:6`) | "The feature extractor is the PyTorch/torchvision Faster R-CNN with a ResNet-50-FPN v2 backbone. The FPN produces multi-scale feature maps at strides of 4, 8, 16, 32, and 64 pixels, each with 256 feature channels." |
| **Section 6.1, disclosure paragraph** (pages 26-27, `06:8`) | "**Potential Representation Leakage Disclosure:** The backbone is initialized with torchvision's default MS COCO pre-trained weights. MS COCO contains the *bottle* category (class index 39/44), so the early convolutional filters already encode edge and shape features of container boundaries. Industrial conveyor line-scan images differ from COCO photographs in lighting, perspective, and resolution, but under formal few-shot benchmark protocols this initialization is a potential source of categorical representation leakage." |
| **The sentence with the marker** (page 27, `06:8`, last sentence of the same paragraph) | "An ImageNet-only initialized adaptation benchmark is logged for future empirical comparison (`\todo{RERUN: ImageNet-only pre-training}`)." |
| **Algorithm 1, line 2** (page 21, `04:285`) | "Init M(θ) with COCO-pretrained ResNet-50-FPN v2 weights (see Section 6.1 for label leakage disclosure)." |

What I can tell you from the project files, so that you can decide:

1. **The three places agree on what was used:** COCO-pretrained weights. No place says ImageNet was used.
2. **The training notebook agrees with them.** `Model_CODE/Model.ipynb`, cell 7, builds the model with `fasterrcnn_resnet50_fpn_v2(weights=FasterRCNN_ResNet50_FPN_V2_Weights.COCO_V1, ...)`. Note that this loads the COCO weights of the whole detector, not of the backbone alone. The paper says "the backbone is initialized". Whether that wording is exact enough is your call.
3. **I found no ImageNet-only run in the project.** No script, notebook, log or result file uses ImageNet-only weights. `TODO_EXPERIMENTS.md` item 1 lists the run as still needed. So "is logged for future empirical comparison" describes a run that, as far as the project shows, has not been made.
4. **A small wording difference:** Algorithm 1 calls it the "label leakage disclosure"; the paragraph is headed "Potential Representation Leakage Disclosure".
5. **How the marker is printed.** It is not a call of the `\todo` macro. It is literal text in a monospace font (`\texttt{\textbackslash todo\{...\}}`), so it prints in black exactly as typed.

### Every `\todo` in the paper

| Where | What | Page in the PDF |
|---|---|---|
| `sections_rewritten/06_implementation_details.tex:8` | the literal text `\todo{RERUN: ImageNet-only pre-training}` | **27** (the paragraph starts on page 26; the marker is on its last two lines, at the top of the text on page 27 under Table 5) |
| `main_ijprai_rewritten.tex:51` | the definition `\newcommand{\todo}...`. It prints nothing | none |

There is no other `\todo`, TODO, FIXME, RERUN, "??" or unresolved reference in the sources or in the text layer of either PDF. The macro `\todo` is defined but never called. **One marker remains in the PDF, and it must go before submission.** The round 6 status file gave its page as 26; the marker itself is on page 27.

## 4. Touching table cells (your item 4)

Logged in `OUT_OF_SCOPE_NOTES.md` (new section at the end), with table, row, column pair and measured gap. Nothing was touched. In short:

- **Table 6:** the Extreme R-CNN row. mAP and FNRdef touch (0.8 pt); the other three gaps are tight (2.7 pt).
- **Table 8:** the Faster R-CNN and Meta R-CNN rows touch (1.3 pt) at four column pairs. The Extreme R-CNN row overlaps by 2.8 pt at the same four.
- **Table 11:** all five rows. *V*0 and *V*1 touch (0.4 to 0.5 pt). *V*2 and *V*3 touch, and FNRdef overlaps Params by about 1.5 pt. *V*4 overlaps at all four pairs by about 3 to 3.6 pt.

Where values overlap, the last digit of the standard deviation is covered and cannot be read with certainty. Crops: `png\tables_pdflatex\table6_p29.png`, `table8_p31.png`, `table11_p35.png`.

## 5. Overleaf (your item 5)

- Folder, ready to upload: `C:\Journal_Paper\overleaf_upload_2026-11-15\` (49 files, 1.8 MB).
- File list: `OVERLEAF_UPLOAD_LIST.md` in this folder.
- Tested: the folder compiles on its own with pdfLaTeX, 0 errors, 0 missing files, 48 pages, and every page is identical to the checked PDF.

**One thing you need to know.** The journal class looks for the biography photos in a folder named after the compile job. Overleaf always names the job `output`, so on Overleaf the class looks in `output/` and not in `main_ijprai_rewritten/`. I tested this: without an `output/` folder the three photos are not found and print as empty boxes. The upload folder therefore carries the three photos twice, in `main_ijprai_rewritten/` and in `output/`. With both, the compile succeeds under either job name. I did not edit the class or the manuscript for this.

## 6. Status (your item 6)

`SUBMISSION_STATUS.md` in this folder. The file of 2026-11-09 in `round6_status_2026-11-09\` is kept as it was, following your rule not to overwrite earlier files.

## Tools added in this round

`layout_tools/`: `escape_damage_scan.py`, `escape_damage_scan2.py`, `pdf_fragment_scan.py`, `round9_compare.py`, `script_string_audit.py`, `table_touch_scan.py`, `table_cell_gaps.py`, `make_overleaf_folder.py`.
