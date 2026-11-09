# Layout changelog, group 5 (biography), 2026-11-09

Manuscript: before `ac386aa`, after: the commit "Biography: class \biophoto macro…" (hash in the project-repo commit message).
Tools: `layout_tools/bio_biophoto.py` (replaces the block; asserts the three texts are verbatim). `layout_tools/layout_integrity.py` gained one named exception, `APPROVED_REMOVED_LENGTHS`, for the removed layout lengths.

## Template convention (`template_ijprai/ws-ijprai.tex` L287–308, `ws-ijprai.cls` L998–1028)
- `\section*{Biographical Sketch and Photo}` after a rule. Then the standard sentence "Upon acceptance … supplied to the Publisher."
- Each author uses `\biophoto{file}{text}`: a 2.3 in minipage; the photo is 1.0 × 1.3 in (`\includegraphics[height=1.3truein,width=1truein]{\ArtDir#1}`), wrapped with `wrapfig`; text is 8/10 pt (`\figurecaptionfont`).
- Two sketches sit side by side. The sample places the second with `\vglue-1.75truein\hspace*{2.45truein}`.
- Template §"Illustrations and Photographs" (L189): "If photographs are to be used, only black and white ones are acceptable."

## Changes (`main_ijprai_rewritten.tex`, biography block, now L157–168)

| Before | After | Reason |
|---|---|---|
| Three full-width manual blocks, each: `\minipage{\textwidth}` with a 1.15 in photo minipage, `\hfill`, a 3.7 in text minipage, `\vspace{0pt}` ×2, and `\figurecaptionfont\baselineskip=10pt`; `\vspace*{10pt}` and `\vspace*{14pt}` ×2 between blocks | `\biophoto{…}{…}\hfill\biophoto{…}{…}` (authors 1 and 2), then `\biophoto{…}{…}` (author 3); no manual spacing | class macro, as requested |
| colour photos `main_ijprai/author*_1x13.{jpg,png}` | grayscale copies in `main_ijprai_rewritten/` (= `\ArtDir` = `\jobname/`): `author1_sulthan_1x13_gray.png` 307×400, `author2_lingesh_1x13_gray.png` 615×800, `author3_george_1x13_gray.png` 615×800 (RGBA flattened on white, then luminance) | template: black-and-white photographs only |

**Deviation from the sample:** the second sketch of a pair is set with `\hfill` on the same line, not with `\vglue-1.75truein\hspace*{2.45truein}`. The sample's negative glue assumes sketches about 1.75 in tall. Ours are 2.4–3.6 in, so the fixed rise would overlap the first sketch.

**Not changed:** all three biography texts are byte-identical (asserted by the script; the diff shows only the wrappers changed). The colour originals in `main_ijprai/` and `profile/` have unchanged MD5 sums (`photo_md5_before.txt`).

## Result
- **Photos:** all three print at 72.0 × 93.6 pt (1.0 × 1.3 in). Pixel aspect ratios are 1.303 / 1.301 / 1.301, so distortion is at most 0.2 %. The PDF embeds them as DeviceGray. Effective resolution is 307 / 615 / 615 dpi.
- **Placement:**
  - p. 47 ends with the references, the rule, the heading and the intro sentence. The class's `\flushbottom` stretches the space above them.
  - p. 48 holds all three sketches: row 1 has authors 1 and 2, row 2 has author 3.
  - No sketch is split across pages.
- **Pages:** 48 before, 48 after.

**Tried and reverted:**
1. `\interlinepenalty=10000` with `\nopagebreak` after the intro, to keep the heading on p. 48. The heading, the intro and the first row then filled p. 48, and author 3 was pushed to p. 49 (49 pages, split section). Measured: heading and intro about 45 pt, row 1 about 290 pt, author 3 288 pt, against a 570 pt text block. No 2 + 1 arrangement of the template layout fits with the heading.
2. `\tolerance=10000` for the sketches. It had no effect: identical output.

## Verification
- **Build:** Tectonic, 0 errors, 0 undefined references or citations, 48 pages, numbering unchanged.
- **Integrity: PASS** (`integrity_after_bio.txt`). The only running-text number difference is the removal of the old layout lengths (`10`×4, `1.15`×3, `0`×6, `3.7`×3, `14`×2), recorded as a named exception that matches exactly. Tables 6–13 and Figs. 12–16 are byte-identical.
- **PNGs:** `png/bio_before_p48.png` (old layout), `png/bio_after_p47.png`, `png/bio_after_p48.png`, `png/bio_after_p47_48.png`.

## Open
- **Gutter overrun:** in the left-hand sketches two wrapped lines run 7.2 pt into the 27.5 pt gutter: the bold name "Mohammed Thameem" (L165) and "at Anna University, Chen-" (L168). Neither line has a legal break inside the 87.6 pt width beside the photo. The template sample handles this with manual `\break`s in the text. Not done here, because the text is frozen and forced breaks are not allowed. The overrun does not reach the right-hand column.
- **Heading position:** the heading and intro sit at the foot of p. 47, with the sketches on p. 48 (see "Tried and reverted").
- **Claims:** the biography claims are unverified; see `BIO_VERIFY.md` (15 of 25 have no supporting file in the project).
- **Photos:** the grayscale photo files are git-ignored like all manuscript images. They are in `manuscript/main_ijprai_rewritten/`.
