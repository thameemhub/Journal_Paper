# Layout changelog, group 4 (gaps below figures), 2026-11-09

Manuscript: before `61a440d`, after `ac386aa`.
Tool: `layout_tools/move_float.py` (moves a float environment byte-for-byte and keeps CRLF line endings). Gap measurement: `layout_tools/measure_gaps.py` (largest blank vertical run inside the text block of each page, from text, vector and image extents).

## Diagnosis

| Page | Before | Cause |
|---|---|---|
| 10 | 66.8 pt blank between the Fig. 2 caption and the text | Not float spacing: the class's `\textfloatsep` stretches by only 2 pt. The page ends at a paragraph end, and the §4.3 heading plus its first lines did not fit, so the page broke early and `\flushbottom` (class line 1241) stretched the short page. Fig. 3 followed on p. 11. |
| 11 | 44.5 pt at the top (Fig. 3 canvas) | Audit gap below Fig. 3 already closed during groups 1–3; the remaining top space is blank canvas inside the Fig. 3 PDF (27.9 pt). |
| 42 | 31.5 pt at the top (Fig. 17 canvas) | Audit gap already closed during groups 1–3; the page is full. The top space is blank canvas inside the Fig. 17 PDF (14.8 pt) plus normal spacing. |

## Change

| File | Change | Rule |
|---|---|---|
| `04_proposed_methodology.tex` | The Fig. 3 `figure` environment (body byte-identical, placement `[!t]` unchanged) moved from after the first paragraph of §4.3 to just before the paragraph "The teacher-student design targets…" in §4.2. | float position only |

Tried and rejected: Fig. 3 placed directly before the §4.3 heading with `[!tb]`. Output was identical, because the float is read when p. 10 is already full.

No `\clearpage`, `\newpage`, `[H]`, `\vspace` or forced breaks were added. The float parameters (`\topfraction` 0.85, `\textfraction` 0.15, `\floatpagefraction` 0.80, counters) were not changed; both figures fit at the top of p. 10 within them.

## Result

| | Before | After |
|---|---|---|
| Pages | 48 | 48 |
| p. 10 | Fig. 2 + 25 lines of text + 66.8 pt stretched gap | Figs. 2 and 3 at top, then text; page full (no stretched gap) |
| p. 11 | Fig. 3 at top, then §4.3 | full text page, §4.3 heading mid-page |
| p. 42 | Fig. 17 + §10.3 | unchanged |
| Float pages | — | Only Fig. 3 moved (p. 11 → p. 10). Every other figure and table, including Tables 6–13 and Figs. 12–16, is on the same page as before. |

Fig. 3 is now on p. 10, one page before its first citation in §4.3 (p. 11).

PNGs: `png/before_pNN.png` (all 48 pages before), `png/after_p10.png`, `png/after_p11.png`, `png/after_p42.png`, `png/floatsB_after_p10.png`.

## Verification
- **Build:** Tectonic, 0 errors, 0 undefined references or citations, numbering unchanged.
- **Integrity** (`layout_integrity.py`, baseline `9075888`): **PASS** (`integrity_after_floatsB.txt`). Running-text numbers identical; Tables 6–13 and Figs. 12–16 byte-identical in source.

## Seen but not changed (outside the item-1 request)
- **Blank canvas inside the diagram PDFs:** Fig. 3 (27.9 pt at the top), Fig. 1 (30.4 pt) and others. Each diagram has a fixed 166.8 pt bounding box. Most of the remaining space between Figs. 2 and 3 on p. 10 (56.6 pt = 18 pt `\floatsep` + 27.9 pt canvas + caption spacing) comes from this. Fixing it means trimming the bounding boxes, which is a diagram change, not a float parameter.
- **p. 35:** float page holding Table 11 and Fig. 13. The 68.5 pt between them is the class's float-page spreading.
- **p. 40:** 54.8 pt above the bottom float Fig. 16 (`[!b]`, results figure).
- **p. 47:** the end of the reference list. The rest of the page is blank because the biography starts on p. 48.
