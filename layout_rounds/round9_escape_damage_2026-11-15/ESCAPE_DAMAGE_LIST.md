# Round 9: escape-sequence damage in the sources (list for approval, nothing applied)

Date: 2026-11-15. No manuscript file was changed in this round so far.

## Item 1 of your message: notation

Recorded as closed. **No rename. Every Greek symbol stays as it is. Tables 9, 11 and 12 are not opened.** Your message overrides the conflicting form answers of this morning. The note to use is `round8_flag2_decisions_2026-11-15\SUBMISSION_NOTE_final.md`.

## Item 2: result of the scan

**One damaged item was found.** It is the `extitbottle` on page 26. Nothing else of this kind is in the sources.

### The item

| | |
|---|---|
| File and line | `sections_rewritten/06_implementation_details.tex`, line 8, column 169 |
| Where on the page | Section 6.1, paragraph "Potential Representation Leakage Disclosure", page 26 |
| Damaged text | a TAB character (byte 0x09) followed by `extit{bottle}` |
| Original | `\textit{bottle}` |
| Inside Tables 6-13 or Figs. 12-16 | No |

**Before** (`<TAB>` stands for the tab character):

```latex
MS COCO contains the <TAB>extit{bottle} category (class index 39/44), so the early convolutional filters
```

**After:**

```latex
MS COCO contains the \textit{bottle} category (class index 39/44), so the early convolutional filters
```

The change is two bytes: the tab becomes `\t`. No word, number or punctuation mark changes.

**Effect on the page:** "extitbottle" becomes *bottle* in italics, as in the original manuscript. The line gets shorter by five letters, so the line breaks of that paragraph may move. I will report whether any page break moves. Current rendering: `png\p26_extit_before.png`.

### How the original was confirmed

| Source | Text at this place |
|---|---|
| `sections/06_implementation_details.tex:8` (original manuscript) | `MS COCO contains the \textit{bottle} category (class index 39/44)` |
| `sections_humanized/06_implementation_details.tex:8` | `MS COCO contains the \textit{bottle} category (class index 39/44)` |
| Manuscript git `448a593` (baseline, 2026-11-09) | `\textit{bottle}` |
| Manuscript git `2501131`, `145f8ca` | `\textit{bottle}` |
| Manuscript git `6ae4b88` "Rewrite Section 6 (Implementation)", 2026-11-09 | TAB + `extit{bottle}`. **The damage enters here** |

**Cause.** `rewrite_tools/sec06.py`, line 15. The replacement text was written as a Python raw string, but it contains `torchvision''s`. The two quote marks end the raw string and start an ordinary one, and in an ordinary string `\t` is a tab. The rest of that string was checked: `\texttt` and `\textbackslash` later in the same paragraph are intact, because that part is taken from the file and not typed in the script.

## What was scanned

36 files: `main_ijprai_rewritten.tex`, the 13 files in `sections_rewritten\` (all captions and table notes are in these files), `references.bib`, `cmex-tounicode.tex`, and the 20 figure and style sources in `figures\src\`. These are all the files the main file reads. Raw output: `scan_sources.txt`, `scan_sources_pass2.txt`, `scan_sources.json`.

| Check | Result |
|---|---|
| Tab inside a line | **1** (the item above) |
| Tab used as indentation | 0 |
| Form feed, backspace, vertical tab, bell, NUL | 0 |
| Carriage return not followed by a line feed | 0 |
| Command names without a backslash, from a fixed list of 120 tails (`extit`, `extbf`, `extrm`, `ewline`, `abular`, `ightarrow`, `rac`, `imes`, `au`, `ho`, `egin`, `lpha`, ...) | **1** (the same item) |
| The same test built from the paper's own commands: for each of the 283 commands in use that start with t, n, r, b, f, v or a, the name without its first letter standing alone | 1 (the same item) |
| A line that starts with the tail of a command after a lost `\n` or `\r` | 0 |
| A table or alignment row that ends in one backslash where two are expected | 0 |
| A doubled backslash in front of a command outside tables | 0 |
| Literal `\t`, `\n`, `\r`, `\f`, `\b`, `\v`, `\a` left as text | 0 damaged. 20 matches are correct LaTeX: `\a` is the loop variable of the snowflake icon (main file and `figstyle.tex`), `\v{c}` is the caron in three author names in `references.bib` |
| Non-ASCII bytes | 0 |

Limits of the scan. The one-letter tails (`o` from `\to`, `u` from `\nu`, `i`) cannot be told from ordinary variables, so they were not tested on their own. A lost `\to` would also leave a tab or a line break, and those are covered by the control-character and line-start checks. Two-letter and three-letter tails (`au`, `ho`, `rac`, `eq`) were tested inside math only.

Nothing damaged is inside Tables 6-13 or Figs. 12-16.

### One observation, not damage

Five section files have mixed line endings (CRLF and LF in the same file): sections 04, 05, 07, 08 and 10. LaTeX treats both the same and the page is not affected. I list it only because you asked about carriage returns. I do not propose to change it.

## PDF text layer before the fix

`scan_pdf_before.txt`, both PDFs.

| Fragment | pdfLaTeX PDF | Tectonic PDF |
|---|---|---|
| `extit` | page 26, once | page 26, once |
| `extbf`, `extrm`, `ewline`, `abular`, `ightarrow`, other tails | 0 | 0 |
| `\todo{RERUN: ImageNet-only pre-training}` | page 27 (your item 3, left as it is) | page 27 |
| Tab (U+0009) | 0 | 0 |
| Other control characters | 0 | 8, on pages 17 and 27. These are the unmapped tall brackets of Eq. (15) and Eq. (20), the known class c of Flag 2. They are not escape damage and the pdfLaTeX PDF does not have them |

The scan also prints 15 matches of `abla` on each PDF. All are the word "ablation".

## If you approve

1. Commit both repositories (before).
2. Replace the tab with `\t` at line 8, by a byte-exact script. No other byte of the file changes.
3. Rebuild both PDFs. Report page count, numbering, and whether any line or page break moved.
4. Run the value-integrity script. It must pass.
5. Repeat the PDF text scan and give you the result.
6. Commit both repositories (after).

**Your approval:**

- [ ] Apply the fix as shown.

Items 3 to 6 of your message are not started. I stopped here as you asked.
