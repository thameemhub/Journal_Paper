"""Round 12, Step 4: remove the C1-C7 markers and the "Cn Change Marker" legend entry from the figure sources.
Usage: python step4_figure_edits.py <figures_src_dir> check|apply
Edits (exact strings, each must occur exactly once):
  fig2_proposed_extreme_rcnn.tex  six marker nodes -> plain coordinates at the same place (so the stream containers
                                  that were fitted around them keep their reference points); legend entry removed,
                                  Defect Box moved into the gap, legend frame shortened and re-centred.
  fig3_change_map.tex             seven markers removed; each two-piece connector becomes one continuous line with the
                                  same colour, width, dash pattern and arrow head; legend entry removed, the two
                                  remaining row-1 entries aligned with the row-2 columns, frame shortened and re-centred;
                                  comments that named C1-C7 rewritten.
  figstyle.tex                    shared legend (\\drawUnifiedLegend, Figs. 8, 10, 11, 17): entry removed, Defect Box moved
                                  into the gap under "Data Flow"; the unused marker styles and colours removed
                                  (cMarkerRed stays: the Fig. 3 connectors use it)."""
import os, re, sys

E = {}

# ---------------- Fig. 2
E['fig2_proposed_extreme_rcnn.tex'] = [
    (r'% Change markers C1-C5, C7 placed outside NE corners without box collisions.', r'% (Layout round 12: the numbered change markers were removed.)'),
    (r'\node[change_marker_h] (m_c2) at ([yshift=3.5mm] img.north) {\textsf{C2}};', r''),
    (r'\node[change_marker_h] (m_c7) at ([yshift=3.5mm] synth.north) {\textsf{C7}};', r''),
    (r'\node[change_marker_h] (m_c1) at ([yshift=3.5mm] s_back.north) {\textsf{C1}};', r'\coordinate (m_c1) at ([yshift=5.75mm] s_back.north); % top edge of the former marker, keeps the container size'),
    (r'\node[change_marker_h] (m_c5) at ([xshift=3.5mm, yshift=3.5mm] hint_loss.north east) {\textsf{C5}};', r''),
    (r'\node[change_marker_h] (m_c3) at ([xshift=3.5mm, yshift=2.5mm] fc_head.north east) {\textsf{C3}};', r'\coordinate (m_c3) at ([xshift=5.75mm, yshift=4.75mm] fc_head.north east); % outer corner of the former marker, keeps the container size'),
    (r'\node[change_marker_h] (m_c4) at ([xshift=3.5mm, yshift=2.5mm] triplet.north east) {\textsf{C4}};', r'\coordinate (m_c4) at ([xshift=5.75mm, yshift=4.75mm] triplet.north east); % outer corner of the former marker'),
    (r'% --- Stream Background Containers (enclosing modules and markers cleanly) ---', r'% --- Stream Background Containers ---'),
    (r'''\begin{scope}[shift={(0.4, 0.18)}]
    \draw[fill=white, draw=gray!30, line width=0.5pt, rounded corners=2pt] (0.0, -0.15) rectangle (15.2, 0.40);''',
     r'''\begin{scope}[shift={(2.15, 0.18)}]
    \draw[fill=white, draw=gray!30, line width=0.5pt, rounded corners=2pt] (0.0, -0.15) rectangle (11.7, 0.40);'''),
    (r'''    \node[change_marker_h] at (8.95, 0.12) {\textsf{Cn}};
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (9.25, 0.12) {Change Marker};
    \draw[draw=red!80!black, fill=red!25, line width=0.6pt] (12.15, -0.02) rectangle (12.5, 0.26);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (12.6, 0.12) {Defect Box};''',
     r'''    \draw[draw=red!80!black, fill=red!25, line width=0.6pt] (8.80, -0.02) rectangle (9.15, 0.26);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (9.25, 0.12) {Defect Box};'''),
]

# ---------------- Fig. 3
F3 = []
F3.append((r'% Synchronized markers C1 to C7 centered directly on vertical connectors.', r'% One continuous connector per column (layout round 12: numbered markers removed).'))
F3.append((r'% CHANGE MARKERS & VERTICAL CONNECTORS (Centered at y = 3.90)', r'% VERTICAL CONNECTORS (one continuous line per column)'))
cols = [('1', 'base_back', 'tgt_back', '2.75', '', 'Dual-Branch Backbone'),
        ('2', 'base_cat', 'tgt_cat', '4.70', '', 'Target Taxonomy / Container Defects'),
        ('3', 'base_head', 'tgt_head', '6.65', '', 'Decoupled Heads'),
        ('4', 'base_tri', 'tgt_tri', '8.60', ', dashed', 'Triplet Loss - Added'),
        ('5', 'base_dist', 'tgt_dist', '10.55', ', dashed', 'Hint Loss - Added'),
        ('6', 'base_sched', 'tgt_sched', '12.50', '', 'Two-Stage Training Schedule'),
        ('7', 'base_synth', 'tgt_synth', '14.45', ', dashed', 'Sample Synthesis - Added')]
for n, b, t, x, dash, name in cols:
    old = ('%% Column %s: C%s (%s)\n'
           '\\node[change_marker_h] (m_c%s) at (%s, 3.90) {\\textsf{C%s}};\n'
           '\\draw[line width=0.7pt, draw=cMarkerRed%s] (%s.south) -- (m_c%s.north);\n'
           '\\draw[-{Latex[length=3pt,width=2.5pt]}, line width=0.7pt, draw=cMarkerRed%s] (m_c%s.south) -- (%s.north);') % (
        n, n, name, n, x, n, dash, b, n, dash, n, t)
    new = ('%% Column %s (%s)\n'
           '\\draw[-{Latex[length=3pt,width=2.5pt]}, line width=0.7pt, draw=cMarkerRed%s] (%s.south) -- (%s.north);') % (n, name, dash, b, t)
    F3.append((old, new))
F3.append((r'''\begin{scope}[shift={(3.1, 0.30)}]
    % Two rows (layout round 3): five entries do not fit on one row at >= 7 pt.
    \draw[fill=white, draw=gray!30, line width=0.5pt, rounded corners=2pt] (0.0, -0.30) rectangle (9.8, 0.66);
    \node[change_marker_h] at (0.35, 0.40) {\textsf{Cn}};
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (0.6, 0.40) {Change Marker};
    \draw[fill=cFrozenFill, draw=cFrozenDraw, line width=0.5pt, rounded corners=1.5pt] (3.25, 0.26) rectangle (3.65, 0.54);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (3.75, 0.40) {Baseline Block};
    \draw[fill=cTrainedFill, draw=cTrainedDraw, line width=0.5pt, rounded corners=1.5pt] (6.5, 0.26) rectangle (6.9, 0.54);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (7.0, 0.40) {Proposed Block};''',
           r'''\begin{scope}[shift={(4.55, 0.30)}]
    % Two rows (layout round 3), four entries since layout round 12 (marker entry removed); columns aligned.
    \draw[fill=white, draw=gray!30, line width=0.5pt, rounded corners=2pt] (0.0, -0.30) rectangle (6.9, 0.66);
    \draw[fill=cFrozenFill, draw=cFrozenDraw, line width=0.5pt, rounded corners=1.5pt] (0.15, 0.26) rectangle (0.55, 0.54);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (0.7, 0.40) {Baseline Block};
    \draw[fill=cTrainedFill, draw=cTrainedDraw, line width=0.5pt, rounded corners=1.5pt] (4.15, 0.26) rectangle (4.55, 0.54);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (4.7, 0.40) {Proposed Block};'''))
E['fig3_change_map.tex'] = F3

# ---------------- shared style
E['figstyle.tex'] = [
    (r'''\definecolor{cMarkerRed}{RGB}{200, 40, 40}      % Change marker outline
\definecolor{cMarkerFill}{RGB}{252, 228, 228}  % Change marker fill (light red)
\definecolor{cMarkerText}{RGB}{90, 18, 18}     % Change marker label (very dark red)''',
     r'''\definecolor{cMarkerRed}{RGB}{200, 40, 40}      % Red connector colour (Fig. 3)'''),
    (r'''    \node[change_marker] at (3.35, 0.0) {\textsf{Cn}};
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (3.70, 0.0) {Change Marker};
    \draw[draw=red!80!black, fill=red!25, line width=0.6pt] (6.25, -0.16) rectangle (6.55, 0.16);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (6.65, 0.0) {Defect Box};''',
     r'''    \draw[draw=red!80!black, fill=red!25, line width=0.6pt] (3.80, -0.16) rectangle (4.10, 0.16);
    \node[anchor=west, font=\fontsize{8.9}{10.8}\selectfont] at (4.20, 0.0) {Defect Box};'''),
    (r'% Two rows (layout round 3): at >= 7 pt final size the seven entries do not fit on one row.',
     r'% Two rows (layout round 3); six entries since layout round 12 (marker entry removed), columns aligned.'),
    (r'% --- Baseline Legend Strip (For Figure 1, no change markers) ---', r'% --- Baseline Legend Strip (For Figure 1) ---'),
]


def marker_style_block(s):
    """the change_marker, change_marker_base and change_marker_h style definitions with their comments"""
    out = []
    for name in ('change_marker_base', 'change_marker', 'change_marker_h'):
        m = re.search(r'\n[ \t]*' + re.escape(name) + r'/\.style=\{.*?\n[ \t]*\},?[ \t]*(?=\n)', s, re.S)
        out.append(m)
    return out


STYLE_COLOURS = E['figstyle.tex'][0]  # the two marker-only colour definitions
E['figstyle.tex'] = E['figstyle.tex'][1:]

if __name__ == '__main__':
    # modes: check | apply (everything) | apply-figures (everything except removing the unused marker styles and
    # colours from figstyle.tex) | styles-diff (print the style removal as a diff, write nothing) | apply-styles
    import difflib
    root, mode = sys.argv[1], sys.argv[2]
    if mode in ('styles-diff', 'apply-styles'):
        p = os.path.join(root, 'figstyle.tex')
        data = open(p, 'rb').read().decode('utf-8')
        crlf = '\r\n' in data
        s0 = data.replace('\r\n', '\n')
        users = [f for f in os.listdir(root) if f.endswith('.tex') and f != 'figstyle.tex'
                 and re.search(r'change_marker|cMarkerFill|cMarkerText', open(os.path.join(root, f), encoding='utf-8').read())]
        print('other files in %s that use the marker styles or colours: %s' % (root, users or 'none'))
        assert not users
        s = s0
        assert s.count(STYLE_COLOURS[0]) == 1
        s = s.replace(STYLE_COLOURS[0], STYLE_COLOURS[1], 1)
        for m in sorted(marker_style_block(s), key=lambda m: -m.start()):
            s = s[:m.start()] + s[m.end():]
        s, k = re.subn(r'\n[ \t]*% Change Marker: 4\.5mm\n[ \t]*% Shared look for both marker sizes:[^\n]*'
                       r'\n[ \t]*% The disc radius is set by[^\n]*\n[ \t]*% 0\.5pt outline is kept inside[^\n]*'
                       r'\n[ \t]*% = half the line width puts the anchors[^\n]*(?=\n)', '', s)
        assert k == 1
        assert 'change_marker' not in s and 'cMarkerFill' not in s and 'cMarkerText' not in s
        sys.stdout.writelines(difflib.unified_diff(s0.splitlines(True), s.splitlines(True), 'figstyle.tex (now)', 'figstyle.tex (proposed)'))
        if mode == 'apply-styles':
            open(p, 'wb').write((s.replace('\n', '\r\n') if crlf else s).encode('utf-8'))
            print('written', p)
        sys.exit(0)
    for f, edits in E.items():
        p = os.path.join(root, f)
        data = open(p, 'rb').read().decode('utf-8')
        crlf = '\r\n' in data
        s = data.replace('\r\n', '\n')
        for a, b in edits:
            n = s.count(a)
            print('%-32s %-70s %d' % (f, a.split('\n')[0][:70], n))
            assert n == 1, (f, a[:80])
            s = s.replace(a, b, 1)
        if f == 'figstyle.tex' and mode in ('check', 'apply'):
            assert s.count(STYLE_COLOURS[0]) == 1
            s = s.replace(STYLE_COLOURS[0], STYLE_COLOURS[1], 1)
            for m in marker_style_block(s):
                assert m, 'marker style not found'
                print('%-32s remove style block: %s' % (f, m.group(0).strip().split('\n')[0]))
            for m in sorted(marker_style_block(s), key=lambda m: -m.start()):
                s = s[:m.start()] + s[m.end():]
            # the five comment lines that described the marker style (they sat directly above it)
            s, k = re.subn(r'\n[ \t]*% Change Marker: 4\.5mm\n[ \t]*% Shared look for both marker sizes:[^\n]*'
                           r'\n[ \t]*% The disc radius is set by[^\n]*\n[ \t]*% 0\.5pt outline is kept inside[^\n]*'
                           r'\n[ \t]*% = half the line width puts the anchors[^\n]*(?=\n)', '', s)
            assert k == 1, 'marker comment block not found'
            assert 'change_marker' not in s and 'cMarkerFill' not in s and 'cMarkerText' not in s
        left = re.findall(r'change_marker|\\textsf\{C[1-7n]\}|Change Marker|\bC[1-7]\b', s)
        print('%-32s left after edit: %s' % (f, left))
        if mode in ('apply', 'apply-figures'):
            open(p, 'wb').write((s.replace('\n', '\r\n') if crlf else s).encode('utf-8'))
