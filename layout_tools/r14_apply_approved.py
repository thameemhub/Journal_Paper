"""Round 14: apply the approved items F4, F5 (Figs. 8 and 10), F8, F11 and F6 to the paper copy manuscript_r14_DRAFT.
Text edits are byte-safe; every 'before' string must occur exactly once. F1 is not applied (no speed was given).
Usage: python r14_apply_approved.py"""
import os

C = r'C:\Journal_Paper\manuscript_r14_DRAFT'
S04 = os.path.join(C, 'sections_rewritten', '04_proposed_methodology.tex')
FIG6B = os.path.join(C, 'figures', 'src', 'fig_supp2b_hint_loss.tex')

EDITS = [
    ('F4 Fig. 1 caption', S04,
     r' Snowflake icons mark modules frozen during Stage~2 adaptation; flame icons mark trainable predictors.}',
     r'}'),
    ('F5 Fig. 8 caption', S04,
     r'Gradients update the decoupled heads at full learning rate ($1.0\times$), the student backbone at fractional rate ($0.1\times$), and leave the teacher completely frozen ($0\times$).}',
     r'Gradients update the decoupled heads at full learning rate ($1.0\times$) and the student backbone at fractional rate ($0.1\times$); the teacher, not shown, stays frozen ($0\times$).}'),
    ('F5 Fig. 10 caption', S04,
     r'Extreme R-CNN adaptation, confidence threshold calibration ($\gamma_{\mathrm{conf}}^* = 0.60$), and the proposed inline conveyor deployment with pneumatic fail-safe actuation.}',
     r'Extreme R-CNN adaptation, calibration, line deployment and production audit.}'),
    ('F8 Fig. 2 caption', S04,
     r'Pooled RoI features branch into decoupled heads: a TwoMLP classification head regularized',
     r'Pooled RoI features branch into decoupled heads: an FC classification head (TwoMLP) regularized'),
    ('F11 Section 4.9 (1)', S04, r'RoI heads are trained (\tikzFlame[0.08])', r'RoI heads are trained (orange boxes)'),
    ('F11 Section 4.9 (2)', S04, r'giving the frozen teacher $\theta_{\mathrm{base}}$ (\tikzSnowflake[0.08])', r'giving the frozen teacher $\theta_{\mathrm{base}}$ (double outline)'),
    ('F11 Section 4.9 (3)', S04, r'The teacher stays frozen (\tikzSnowflake[0.08])', r'The teacher stays frozen (double outline)'),
]

# F6: Fig. 6(b) flow as in Eq. (15) and Section 4.6: difference -> Feature Loss -> (x) gate -> Hint Loss
F6_OLD = r'''\node[opcircle] (diff) at (20.5,32) {$\ominus$};
\node[lbl, left=0.6mm of diff] {$\mathbf{F}^S - \mathbf{F}^T$};
\node[loss, minimum width=17mm] (feat_loss) at (43,32) {Feature Loss\\$\|\cdot\|_F^2$};
\draw[aLoss] (diff) -- (feat_loss);

\node[loss, minimum width=17mm] (final_loss) at (43,19.5) {Hint Loss\\$\lambda_d=10.0$};
\draw[aLoss] (feat_loss) -- (final_loss);

\node[control, minimum width=17mm] (gate) at (14,8) {Base Gate\\$\mathbf{1}_{\mathrm{base}}(X)$};
\node[opcircle] (mult) at (43,8) {$\otimes$};
\draw[aData] (gate) -- (mult);
\draw[aData] (mult) -- (final_loss);

\node[note, anchor=south east] at (60.5,0.3) {Base: $\lambda_d=10.0$, Novel: $0$};'''
F6_NEW = r'''% Round 14 (approved F6): the order follows Eq. (15) and Section 4.6 -- difference, Feature Loss, gate (x), Hint Loss.
\node[opcircle] (diff) at (22,33) {$\ominus$};
\node[lbl] (fdiff) at (7.5,33) {$\mathbf{F}^S - \mathbf{F}^T$};
\draw[aData] (fdiff.east) -- (diff.west);
\node[loss, minimum width=17mm] (feat_loss) at (43,33) {Feature Loss\\$\|\cdot\|_F^2$};
\draw[aLoss] (diff) -- (feat_loss);

\node[control, minimum width=17mm] (gate) at (14,21) {Base Gate\\$\mathbf{1}_{\mathrm{base}}(X)$};
\node[opcircle] (mult) at (43,21) {$\otimes$};
\draw[aLoss] (feat_loss) -- (mult);
\draw[aData] (gate) -- (mult);

\node[loss, minimum width=17mm] (final_loss) at (43,9.5) {Hint Loss\\$\lambda_d=10.0$};
\draw[aData] (mult) -- (final_loss);

\node[note, anchor=south west] at (0.5,0.3) {Base: $\lambda_d=10.0$, Novel: $0$};'''
EDITS.append(('F6 Fig. 6(b) order', FIG6B, F6_OLD, F6_NEW))

if __name__ == '__main__':
    for name, path, a, b in EDITS:
        data = open(path, 'rb').read()
        crlf = b'\r\n' in data
        s = data.decode('utf-8')
        a2 = a if a in s else a.replace('\n', '\r\n')
        b2 = b if a in s else b.replace('\n', '\r\n')
        n = s.count(a2)
        assert n == 1, (name, n)
        open(path, 'wb').write(s.replace(a2, b2).encode('utf-8'))
        print('applied:', name)
