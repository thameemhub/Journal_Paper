import io
p = r'C:\Journal_Paper\manuscript\sections_rewritten\04_proposed_methodology.tex'
s = io.open(p, encoding='utf-8', newline='').read()
R = [(r'trainable \textbf{Student Backbone} and their FPNs, and a \textbf{Hint Loss}',
      r'trainable \textbf{Student Backbone} and their FPNs. A \textbf{Hint Loss}'),
     (r'(Table~\ref{tab:box_scale_stats}); this is a possible reason that single-stage',
      r'(Table~\ref{tab:box_scale_stats}). This is a possible reason that single-stage')]
for a, b in R:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
