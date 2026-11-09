"""Round 4: approved non-version changes (Q7, U48 in Sec 1-2, Q5 a/b). Each replacement must match once."""
import io
B = 'C:\\Journal_Paper\\manuscript\\sections_rewritten\\'
EDITS = [
    # Q7 (approved exception to protected math): Section 6 equation
    ('06_implementation_details.tex',
     r'    \lambda_{\mathrm{hint}} = 10.0, \quad \lambda_{\mathrm{tri}} = 0.5, \quad m = 0.3, \quad s = 20.0',
     r'    \lambda_d = 10.0, \quad \lambda_t = 0.5, \quad m = 0.3, \quad s = 20.0'),
    # Q5 a: Section 1 contribution 2
    ('01_introduction.tex',
     r'($\lambda_{\mathrm{hint}} = 10.0$, $\lambda_{\mathrm{tri}} = 0.5$, $m = 0.3$)',
     r'($\lambda_d = 10.0$, $\lambda_t = 0.5$, $m = 0.3$)'),
    # Q5 b: Section 4 L258 parentheticals
    ('04_proposed_methodology.tex',
     r'where $\lambda_d = 10.0$ (also denoted as distillation weight $\lambda_{\mathrm{hint}}$) and $\lambda_t = 0.5$ (metric triplet weight $\lambda_{\mathrm{tri}}$) represent',
     r'where $\lambda_d = 10.0$ (distillation weight) and $\lambda_t = 0.5$ (metric triplet weight) represent'),
    # U48: Sections 1 and 2
    ('01_introduction.tex',
     r'episodic meta-learning, and fully supervised YOLO baselines on this task.',
     r'episodic meta-learning, and limited-data YOLO baselines on this task.'),
    ('02_related_work.tex',
     r'rarely compared directly with fully supervised YOLO baselines.',
     r'rarely compared directly with YOLO baselines.'),
]
for fn, old, new in EDITS:
    p = B + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == 1, (fn, s.count(old), old[:60])
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
    print('ok', fn)
