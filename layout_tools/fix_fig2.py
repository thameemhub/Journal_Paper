"""Fig. 2 layout fixes (positions/sizes only; no text changed)."""
import io
SRC = 'C:\\Journal_Paper\\manuscript\\figures\\src\\'


def edit(fn, pairs):
    p = SRC + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, a)
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok', fn)


edit('fig2_proposed_extreme_rcnn.tex', [
    (r'\path[use as bounding box] (0, 0) rectangle (16.0, 7.41);', r'\path[use as bounding box] (0, 0) rectangle (16.0, 7.80);'),
    (r'\begin{scope}[shift={(0.4, 0.35)}]', r'\begin{scope}[shift={(0.4, 0.18)}]'),
    (r'\draw[aData] (3.6, 0.12) -- (4.2, 0.12);', r'\draw[aData] (3.85, 0.12) -- (4.45, 0.12);'),
    (r'at (4.25, 0.12) {Data Flow};', r'at (4.5, 0.12) {Data Flow};'),
    (r'\draw[aGrad] (6.2, 0.12) -- (6.8, 0.12);', r'\draw[aGrad] (6.35, 0.12) -- (6.95, 0.12);'),
    (r'at (6.85, 0.12) {Loss Link};', r'at (7.0, 0.12) {Loss Link};'),
    (r'\node[change_marker_h] at (8.8, 0.12) {\textsf{Cn}};', r'\node[change_marker_h] at (8.95, 0.12) {\textsf{Cn}};'),
    (r'at (9.1, 0.12) {Change Marker};', r'at (9.25, 0.12) {Change Marker};'),
    (r'(12.0, -0.02) rectangle (12.35, 0.26);', r'(12.15, -0.02) rectangle (12.5, 0.26);'),
    (r'at (12.45, 0.12) {Defect Box};', r'at (12.6, 0.12) {Defect Box};'),
])
# figstyle.tex token_in_h minimum size 5.1mm -> 7.2mm applied directly (unique context edit)
