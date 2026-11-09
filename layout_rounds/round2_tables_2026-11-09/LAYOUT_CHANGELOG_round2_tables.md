# Layout changelog, group 2 (Tables 1–5), 2026-11-09

Manuscript commits:
- `8987883`: new `figures/src/tablestyleA.tex`, input in the preamble
- `e8b45f9`: Table 1
- `b746143`: Table 2
- `118f827`: Table 3, plus flush-left notes
- `c7d9ae9`: Table 4
- `e39690c`: Table 5

PNGs are in `png/`: `tableN_before_*.png` (from the group 1 build) and `tableN_after_pNN.png`. Integrity reports are in `integrity_after_tableN.txt`.

## Shared macros (new file `figures/src/tablestyleA.tex`, used only by Tables 1–5)

| Macro | Purpose | Template rule |
|---|---|---|
| `\tabcolsepA` = 4 pt, `\tablesetupA` (= `\tablefontsize` + `\tabcolsep{\tabcolsepA}`) | One column padding for all five tables. It replaces the per-table 1.8 / 2.5 / 2.0 / 2.0 / 2.0 pt. | Tables in 8 pt (`\tablefont` = `\footnotesize`) |
| `tabularboxA` environment | Boxes the tabular and records its width in `\tabwidthA` | Template `\tbl` sets the note box to the table width (`\tabledim`) |
| `\tablenoteA{}` | Note at table width, flush left, same "**Note:**" label and font as the shared `\tablenote` | Template: "Notes to tables are placed below the final row of the table and should be flushleft"; `tabnote` uses `\hsize\tabledim` |

Not changed: `tablestyle.tex` (`\tablenote`, `\numstd`, `\bnumstd`, `\tablefontsize`, global `\tabcolsep` and `\arraystretch`). `git diff 9075888 -- figures/src/tablestyle.tex sections_rewritten/07… 08… 09… 10…` is empty.

## Per table

| Table | File, lines | Before | After | Width |
|---|---|---|---|---|
| 1 `tab:head_layer_config` (p. 15) | `04_proposed_methodology.tex` L139–158 | `p{16pt} p{44pt} p{44pt} C{48pt} C{44pt} p{120pt}`, `\tabcolsep` 1.8 pt. Defects: "Branch" and "Layer" headers overlapped ("BrandLayer"); "Hypersphere" touched "Non-parametric"; "12,544 → 1024" and "Act. / Norm" values wrapped; "V2–" / "V4" orphan breaks. | `l l l c c P{76pt}` in `tabularboxA`. Every state cell breaks the same way ("Frozen V0–V1;" / "Trainable V2–V4"); headers separated. A `tabularx` attempt was dropped because its X column did not wrap inside the measuring box and overran the rule. | 342.9 pt |
| 2 `tab:dataset_counts` (p. 24) | `05_…` L25–41 | `p{56pt} p{64pt} C{44pt}…`, 2.5 pt; centred counts (2,378 against 473 not aligned) | `l l r r r r`. Counts right-aligned, so the digits line up. | 345.0 pt |
| 3 `tab:box_scale_stats` (p. 24) | `05_…` L55–69 | `p{54pt} C{28pt} C{26pt} C{46pt} C{46pt} C{38pt} C{50pt}`, 2.0 pt; centred values (81.0 px against 201.0 px not aligned) | `l c r R{36pt} R{36pt} R{30pt} R{40pt}`. Values right-aligned, so decimals line up (each column keeps its one decimal); headers wrap to two lines. A first try with natural-width headers made the table 380 pt wide, beyond the block, and was replaced. | 291.5 pt |
| 4 `tab:related_datasets` (p. 26) | `05_…` L98–114 | `p{54pt} p{110pt} C{36pt} C{28pt} C{44pt} C{38pt}`, 2.0 pt. Defects: "KolektorSDD2" overflowed into the Domain column; "150,000+" overflowed into Annotation; justified Domain text with stretched gaps and hyphenation. | `l P{80pt} P{38pt} r P{38pt} l`. Ragged-right text columns, no overflow, no hyphenation. A first try at 84 pt / natural widths came out 369 pt wide and was narrowed. | 345.5 pt |
| 5 `tab:cross_dataset_specs` (p. 27) | `05_…` L127–140 | `p{54pt} p{115pt} C{28pt} C{28pt} C{28pt} C{44pt}`, 2.0 pt. Defects: justified Domain column hyphenated "in-spection", "deforma-tion", "sort-ing"; bold headers "Classes Classes Images" ran together; "Primary Line" wrapped. | `l P{104pt} c c r l`; header "Licence" → "License" (author-approved spelling fix) | 340.5 pt |

## Verification
- **Build:** Tectonic, 0 errors, 0 undefined references or citations, 48 pages (48 before group 2). Figure, table, algorithm and equation numbering is unchanged.
- **Value integrity** (`layout_tools/layout_integrity.py`, baseline `9075888`): **PASS**.
  - Running-text numbers are identical in every file.
  - All 13 tables' cell strings are identical row by row. The one exception is the approved Table 5 header "Licence" → "License", recorded as a named exception in the script.
  - Tables 6–13 and Figs. 12–16 are byte-identical.
- **Width:** all five tables lie inside the 360 pt block (measured from the rule and text extents in the PDF: 122.4–482.4 pt).
- **Overfull boxes:** the diagnostic build (`diag_overfull.py`) finds 0 overfull \hbox and 0 underfull \hbox in the whole paper. Content inside `lrbox` does not report overfull, which is why widths were also measured directly.
- **Visual check** (120 dpi): pp. 15, 24, 26 and 27.
  - No merged headers, no cell text touching a neighbour or a rule, and no hyphenated table words.
  - No ± values occur in Tables 1–5.
  - Decimals align in Tables 2 and 3.
  - Notes match their table's width, are flush left, and are clear of the next paragraph.
- **Placement:** unchanged (`[!t]` / `[!htbp]`). Each table stays on the page of, or the page after, its first citation.

## Open items (unchanged, in `TABLE_FLAGS.md`)
- T1: the Table 3 Boxes column sums to 2,378, but its note says 2,500.
- T4: Fig. 17 shows 1.2 m/s, but the text says 1.5 m/s at 600 BPM.
- T3: Table 5 External D lists 0 base classes, but Table 10 reports a base AP for it.
