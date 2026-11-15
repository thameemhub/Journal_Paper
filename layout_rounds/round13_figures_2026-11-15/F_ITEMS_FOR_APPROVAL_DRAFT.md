# Round 13 follow-up: proposals for approval and script review (report only, draft of 2026-11-15)

Nothing was rebuilt or applied. The manuscript is unchanged since commit `6670b5e`.

## Your open fields

| Item | What your message says | What I did |
|---|---|---|
| 1. Contact sheets | the review field was left blank ("[AUTHOR: reviewed all 12 figures yes/no ...]") | no figure was listed for redrawing, so nothing was redone. Please still confirm that you reviewed them |
| 3. F12 (Fig. 9 crossing) | accepted unless listed in item 1 | accepted; nothing changed |
| 5. F1 (Fig. 17 speed) | the speed field was left blank ("[AUTHOR: the correct belt speed is ___ m/s]") | changed nothing, as you instructed. Fig. 17 still reads 1.2 m/s and the text 1.5 m/s |
| 7. Merges | none | none |

## 2. F11: Section 4.9 sentence (before and after, not applied)

File `sections_rewritten/04_proposed_methodology.tex`, line 269 (page 20). The paragraph has two sentences with icons. Only the icons change; the words around them stay.

**Before (source):**

> In \textbf{Stage~1: Base Pre-Training} (Fig.~\ref{fig:training_schedule}), the backbone (ResNet-50) and RoI heads are trained (**\tikzFlame[0.08]**) on the base corpus $\mathcal{D}_{\mathrm{base}}$ (681 images), giving the frozen teacher $\theta_{\mathrm{base}}$ (**\tikzSnowflake[0.08]**). [...] The teacher stays frozen (**\tikzSnowflake[0.08]**), the student updates at a fractional learning rate ($0.1\times$), and the decoupled heads train at the full rate ($1.0\times$), with the hint loss ($\lambda_d = 10.0$) as regularizer, to give the final adapted detector.

**After (source):**

> In \textbf{Stage~1: Base Pre-Training} (Fig.~\ref{fig:training_schedule}), the backbone (ResNet-50) and RoI heads are trained (**orange boxes**) on the base corpus $\mathcal{D}_{\mathrm{base}}$ (681 images), giving the frozen teacher $\theta_{\mathrm{base}}$ (**double outline**). [...] The teacher stays frozen (**double outline**), the student updates at a fractional learning rate ($0.1\times$), and the decoupled heads train at the full rate ($1.0\times$), with the hint loss ($\lambda_d = 10.0$) as regularizer, to give the final adapted detector.

**As printed after the change:** "...the backbone (ResNet-50) and RoI heads are trained (orange boxes) on the base corpus D_base (681 images), giving the frozen teacher θ_base (double outline). ... The teacher stays frozen (double outline), the student updates at a fractional learning rate (0.1×)..."

**Notes:**
- "(orange boxes)" relies on colour. In grayscale the trainable boxes are the single-outlined, rounded ones, and the legend names them "Trainable". If you prefer wording that does not depend on colour, use **"(Trainable in the legend)"** and **"(Frozen in the legend)"** in place of the three parentheses.
- The two icon macros `\tikzFlame` and `\tikzSnowflake` stay defined in the main file. After this change, nothing in the text would use them. Fig. 10 draws its own snowflake from the figure style file.
- No number changes.

## 4. Caption fixes F4, F5, F8 (before and after, not applied)

### F4, Fig. 1 (`04_proposed_methodology.tex`, line 11)

| Before | After |
|---|---|
| Standard Faster R-CNN baseline under the Two-Stage Fine-Tuning Approach (TFA). A ResNet-50 backbone with Feature Pyramid Network (FPN) feeds the RPN, and a single box head shares parameters between classification and bounding-box regression. **Snowflake icons mark modules frozen during Stage~2 adaptation; flame icons mark trainable predictors.** | Standard Faster R-CNN baseline under the Two-Stage Fine-Tuning Approach (TFA). A ResNet-50 backbone with Feature Pyramid Network (FPN) feeds the RPN, and a single box head shares parameters between classification and bounding-box regression. |

The last sentence is deleted. Fig. 1 shows no icons, and all its modules are drawn in the trainable style, so the sentence describes nothing in the figure. No claim is added.

### F5, Fig. 8 (line 243)

| Before | After |
|---|---|
| [...] Gradients update the decoupled heads at full learning rate ($1.0\times$), the student backbone at fractional rate ($0.1\times$), **and leave the teacher completely frozen ($0\times$).** | [...] Gradients update the decoupled heads at full learning rate ($1.0\times$) and the student backbone at fractional rate ($0.1\times$); **the teacher, not shown, stays frozen ($0\times$).** |

The 0× value and the fact are kept; the caption now says the teacher is not drawn.

### F5, Fig. 10 (line 316)

| Before | After |
|---|---|
| Industrial inspection and few-shot adaptation lifecycle. Panel~(a): offline base pre-training and qualification audit. Panel~(b): support acquisition ($K=10$), Extreme R-CNN adaptation, **confidence threshold calibration ($\gamma_{\mathrm{conf}}^* = 0.60$), and the proposed inline conveyor deployment with pneumatic fail-safe actuation.** | Industrial inspection and few-shot adaptation lifecycle. Panel~(a): offline base pre-training and qualification audit. Panel~(b): support acquisition ($K=10$), Extreme R-CNN adaptation, **calibration, line deployment and production audit.** |

**Note: this removes the value γ*_conf = 0.60 and the words about pneumatic fail-safe actuation from this caption.** Both stay in the text: the value in Section 4.10 and Section 6.3, the actuation in Section 10 and Fig. 17. If you prefer to keep the value, use instead: "...Extreme R-CNN adaptation, confidence threshold calibration ($\gamma_{\mathrm{conf}}^* = 0.60$, not shown in the figure), line deployment and production audit."

### F8, Fig. 2 (line 32)

| Before | After |
|---|---|
| [...] Pooled RoI features branch into decoupled heads: **a TwoMLP classification head** regularized by Siamese cosine triplet loss ($\lambda_t = 0.5, m = 0.3$), and a Conv-4 regression head for tight boundary localization. | [...] Pooled RoI features branch into decoupled heads: **an FC classification head (TwoMLP)** regularized by Siamese cosine triplet loss ($\lambda_t = 0.5, m = 0.3$), and a Conv-4 regression head for tight boundary localization. |

"Siamese" stays as it is (an open item).

## 6. F6: Fig. 6(b) against Eq. (15) (nothing applied)

**Eq. (15)**, `04_proposed_methodology.tex` line 189:

$$\mathcal{L}_{\mathrm{hint}} = \frac{1}{\sum_{b=1}^B \mathbf{1}_{\mathrm{base}}(X_b)} \sum_{b=1}^B \mathbf{1}_{\mathrm{base}}(X_b) \left[ \frac{1}{L} \sum_{l=1}^L \frac{1}{C_l H_l W_l} \left\| \mathbf{F}_{l}^{S,b} - \mathbf{F}_{l}^{T,b} \right\|_F^2 \right]$$

**The text describing the figure** (Section 4.6, line 185): "Corresponding levels are subtracted (⊖) and penalized with the squared Frobenius norm (**Feature Loss**, ‖·‖²_F). The binary **Base Gate** 1_base(X) then multiplies this term (⊗), so the final **Hint Loss** applies only to training frames that contain base-class packaging instances."

| Step | Eq. (15) and Section 4.6 | Fig. 6(b) now (as before the redraw) | Proposed order |
|---|---|---|---|
| 1 | difference F^S − F^T per level | label "**F**^S − **F**^T" beside ⊖, **no arrow into ⊖** | arrow from "**F**^S − **F**^T" into ⊖ |
| 2 | squared Frobenius norm, averaged over levels (bracket) | ⊖ → Feature Loss ‖·‖²_F (dashed) | ⊖ → Feature Loss ‖·‖²_F (dashed), unchanged |
| 3 | multiplied by the gate 1_base(X_b) | Base Gate → ⊗ (solid); **⊗ has no second input** | Base Gate → ⊗ (solid), unchanged |
| 4 | the gated term goes into the hint loss | **Feature Loss → Hint Loss directly (dashed)**, bypassing ⊗ | **Feature Loss → ⊗** (dashed), so ⊗ multiplies the feature loss by the gate |
| 5 | normalised over base images; weighted by λ_d = 10.0 in Eq. (18) | ⊗ → Hint Loss λ_d = 10.0 (solid) | ⊗ → Hint Loss λ_d = 10.0, unchanged |

**What the proposed order changes in the figure:**
- One arrow is re-routed: Feature Loss now points into ⊗, not into Hint Loss. To make room, ⊗ moves between Feature Loss and Hint Loss, or Hint Loss moves right of ⊗.
- One arrow is added: from "**F**^S − **F**^T" into ⊖.
- No block, label or number changes.

**Why:** in the current figure, ⊗ multiplies the gate by nothing. Section 4.6 and Eq. (15) both put the gate on the feature loss term.

**What I need from you:**
1. Approve the proposed order as it stands, or the version without the added arrow into ⊖.
2. Confirm whether "λ_d = 10.0" should stay in the Hint Loss box. In Eq. (15) the hint loss has no λ_d; it is applied in Eq. (18). The figure has always shown it there; I have not changed it and do not propose to.

## 8. The two check scripts

### `layout_tools\r13_grayscale_check.py`

**What it measures.** It reads every colour defined with `\definecolor{...}{HTML}{...}` in the shared figure style file and computes three things for each:
- its grey value as a grayscale printer would print it (Y = 0.299 R + 0.587 G + 0.114 B, 0 = black, 1 = white);
- its relative luminance by the WCAG 2.1 formula;
- the WCAG contrast ratio of each text colour (body text, container titles and notes, red arrow labels) against white and against every box fill.

It then prints the grey difference between every pair of box fills, which shows how far apart two roles print in grayscale. Finally it renders every figure in grayscale at 200 dpi for the visual check.

**What it does not do.** It does not decide whether two roles are distinguishable; I judged that from the grey differences and the grayscale renders. The numbers in section 4 of the verification report come from it:
- the grey values (frozen 0.92, trainable 0.86, loss 0.83 and the rest);
- the frozen-trainable difference of 0.06;
- the contrast minimums: 5.7:1 for text in use, and 4.0:1 as the lowest theoretical pair (red label on the defect fill), which does not occur in any figure.

### `layout_tools\r13_textlayer_scan.py`

**What it measures.** For one "before" and one "after" PDF of the paper, it reads every page separately in its own process; reading all pages in one process crashes this PyMuPDF build. For every text span it reports:
- white text (all colour components above 0.9);
- invisible text (render mode 3);
- transparent text (opacity below 0.99);
- text under 3 pt;
- characters whose box lies outside the page.

In the extracted page text it counts:
- U+FFFD and private-use characters;
- tabs and other control characters;
- command fragments such as `extit` or a backslash followed by letters.

Finally it compares the set of non-ASCII characters in the two PDFs and lists any that are new.

**What it does not do.** It does not judge whether a character is correct for its context; the content check does that per figure. The rows of section 3 of the verification report are its output for both builds.

**Where the per-figure numbers came from.** These came from a third script, `layout_tools\r13_check.py`, not from these two:
- **width and height:** the page box of the figure PDF in millimetres;
- **smallest text and smallest script:** the smallest span size, with spans smaller than the figure's largest size and under 7.8 pt counted as scripts;
- **thinnest line:** stroked drawings only, excluding arrow tips, whose width PyMuPDF under-reports on rotated tips;
- **arrow counts:** `\draw` commands between two named nodes in the old and new TikZ sources;
- **words:** the multiset of words in the old and new text layers.

The full source of the two scripts follows. These are the versions that produced the verification report, unchanged since.

#### `layout_tools\r13_grayscale_check.py`

```python
"""Round 13: grayscale and contrast check of the figure palette and the redrawn figures. Read-only.
Usage: python r13_grayscale_check.py <figjournal.tex> <pdf_dir> <out_dir> <name> [<name> ...]
1. Reads every \\definecolor{name}{HTML}{RRGGBB} from the style file and computes relative luminance (WCAG 2.1).
2. Contrast ratio of each text colour on white and on every fill colour (WCAG: 4.5:1 for small text).
3. Grayscale difference between every pair of box fills (as printed on a grayscale printer: Y = 0.299R + 0.587G + 0.114B).
4. Renders every figure in grayscale at 200 dpi to <out_dir> for the visual check."""
import itertools, os, re, sys
import fitz

style, pdf_dir, out = sys.argv[1], sys.argv[2], sys.argv[3]
names = sys.argv[4:]
os.makedirs(out, exist_ok=True)
cols = dict(re.findall(r'\\definecolor\{(\w+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}', open(style, encoding='utf-8').read()))
rgb = {k: tuple(int(v[i:i + 2], 16) / 255 for i in (0, 2, 4)) for k, v in cols.items()}


def lum(c):
    f = lambda x: x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = map(f, c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


gray = lambda c: 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
fills = [k for k in rgb if k.endswith('Fill')]
texts = ['inkText', 'inkSoft', 'arrLoss']
print('colour        hex      grey (0-1)')
for k in rgb:
    print('  %-12s #%s  %.3f' % (k, cols[k], gray(rgb[k])))
print('\ncontrast ratio of text colours (>= 4.5 needed for small text)')
worst = 99
for t in texts:
    row = [('white', ratio(rgb[t], (1, 1, 1)))] + [(f, ratio(rgb[t], rgb[f])) for f in fills]
    worst = min(worst, min(r for _, r in row))
    print('  %-8s ' % t + '  '.join('%s %.1f' % (f, r) for f, r in row))
print('  lowest: %.1f:1' % worst)
print('\ngrey difference between box fills (how far apart two roles print in grayscale)')
for a, b in itertools.combinations(fills, 2):
    print('  %-8s %-8s %.3f' % (a, b, abs(gray(rgb[a]) - gray(rgb[b]))))
print('\nline colours against white (strokes): ' + '  '.join('%s %.1f:1' % (k, ratio(rgb[k], (1, 1, 1))) for k in rgb if k.endswith('Line') or k.startswith('arr')))
for n in names:
    d = fitz.open(os.path.join(pdf_dir, n + '.pdf'))
    d[0].get_pixmap(dpi=200, colorspace=fitz.csGRAY).save(os.path.join(out, n + '_gray.png'))
print('\ngrayscale renders written: %d' % len(names))
```

#### `layout_tools\r13_textlayer_scan.py`

```python
"""Round 13, Step 5: text-layer scan of the whole paper. Read-only.
Usage: python r13_textlayer_scan.py <before.pdf> <after.pdf>
Reports for the after PDF: white, invisible (render mode 3), transparent, off-page and sub-3-pt characters,
U+FFFD and private-use characters, tabs and control characters, command fragments; and the non-ASCII characters
that occur in the after PDF but not in the before PDF (new symbols).
Each page is read in its own process (worker mode: --page <pdf> <index>), because get_texttrace over many pages
in one process crashes this PyMuPDF build."""
import collections, json, re, subprocess, sys

FRAG = re.compile(r'(?<![A-Za-z])(extit|extbf|ewline|abular|ightarrow|textsf|mathrm|includegraphics|begin\{|end\{)|\\[A-Za-z]{2,}')


def page(path, i):
    import fitz
    pg = fitz.open(path).load_page(i)
    R = pg.rect
    res = collections.defaultdict(list)
    for tr in pg.get_texttrace():
        s = ''.join(chr(c[0]) for c in tr['chars'])
        if not s.strip():
            continue
        col = tr.get('color') or (0, 0, 0)
        if len(col) >= 3 and min(col[:3]) > 0.9:
            res['white'].append(s[:30])
        if tr.get('type') == 3:
            res['invisible'].append(s[:30])
        if tr.get('opacity', 1) < 0.99:
            res['transparent'].append(s[:30])
        if tr['size'] < 3:
            res['under 3 pt'].append([s[:30], round(tr['size'], 2)])
        for c in tr['chars']:
            b = fitz.Rect(c[3])
            if not b.is_empty and not R.contains(b):
                res['off page'].append(chr(c[0]))
    t = pg.get_text()
    chars = collections.Counter()
    for ch in t:
        o = ord(ch)
        if o == 0xFFFD:
            res['replacement U+FFFD'].append(1)
        elif 0xE000 <= o <= 0xF8FF or o >= 0xF0000:
            res['private use'].append(hex(o))
        elif ch == '\t' or (o < 32 and ch != '\n') or o == 0x7F:
            res['tab or control'].append(hex(o))
        if o > 127:
            chars[ch] += 1
    res['command fragment'] = [m.group(0) for m in FRAG.finditer(t)]
    print(json.dumps(dict(res=res, chars=chars), ensure_ascii=False))


def scan(path):
    import fitz
    n = fitz.open(path).page_count
    res, chars = collections.defaultdict(list), collections.Counter()
    for i in range(n):
        r = subprocess.run([sys.executable, __file__, '--page', path, str(i)], capture_output=True, text=True, encoding='utf-8')
        if r.returncode:
            res['page could not be read'].append(i + 1)
            continue
        j = json.loads(r.stdout)
        for k, v in j['res'].items():
            res[k] += [(i + 1, x) for x in v]
        chars.update(j['chars'])
    return res, chars


if __name__ == '__main__':
    if sys.argv[1] == '--page':
        page(sys.argv[2], int(sys.argv[3]))
        sys.exit(0)
    rb, cb = scan(sys.argv[1])
    ra, ca = scan(sys.argv[2])
    print('after: %s' % sys.argv[2])
    for k in ('white', 'invisible', 'transparent', 'under 3 pt', 'off page', 'replacement U+FFFD', 'private use', 'tab or control',
              'command fragment', 'page could not be read'):
        print('  %-22s %d %s' % (k, len(ra[k]), ra[k][:8]))
    new = {('U+%04X %s' % (ord(c), c)): n for c, n in ca.items() if c not in cb}
    gone = {('U+%04X %s' % (ord(c), c)): n for c, n in cb.items() if c not in ca}
    print('  non-ASCII characters new in the after PDF: %s' % new)
    print('  non-ASCII characters no longer present:     %s' % gone)
    print('  before, for comparison: tab or control %d, replacement %d, under 3 pt %d' % (len(rb['tab or control']), len(rb['replacement U+FFFD']), len(rb['under 3 pt'])))
```

**Stopped here. Nothing was applied or rebuilt.**
