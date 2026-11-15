| Class | What it is | PyMuPDF | pdfminer.six | pdftotext | Pages (PyMuPDF) |
|---|---|---|---|---|---|
| (a) | Greek letter + Latin letter in one token | 69 | 69 | 73 | 3 (x4), 6, 7 (x3), 8, 9 (x2), 10 (x2), 11 (x2), 12, 16 (x4), 17, 19 (x11), 20 (x5), 21 (x8), 22 (x4), 27 (x2), 28 (x7), 34 (x8), 35, 36, 43 |
| Greek only | Greek letter, no Latin letter in the token (not mixed) | 27 | 27 | 23 | 6, 7 (x3), 12 (x2), 21 (x5), 22 (x2), 25 (x2), 28 (x3), 32 (x5), 37, 42 (x3) |
| (b) | Math alphanumeric symbol U+1D400-1D7FF | 0 | 0 | 0 | none |
| (c) | Unmapped operator or delimiter | 22 | 26 | 0 (no font data; see text) | 6, 7 (x2), 8, 12, 13 (x3), 17 (x8), 18, 19, 27 (x3), 43 |
| (d) | Ligature mismapping | 8 | 8 | 8 | 2, 12, 20 (x2), 26, 28, 48 (x2) |
| (e) | Greek outside math | 0 | 0 | 0 (no font data; see text) | none |
| (f) | Other | 16 | 17 | 16 | 8 (x2), 12, 14, 17, 18 (x8), 21 (x3) |
