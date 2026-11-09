import io
p = r'C:\Journal_Paper\rewrite_tools\sec09.py'
s = io.open(p, encoding='utf-8').read()
R = [(r"and $22.8\%$ are under 32 pixels (Table~\ref{tab:box_scale_stats}), which may make",
      r"and $22.8\%$ are under 32 pixels, which may make"),
     (r"($44.4\%$ discrete instance recall; Section~\ref{subsec:diagnostic_failure_modes}).",
      r"($44.4\%$ discrete instance recall, discussed above)."),
     (r"keep confidence scores of at least $0.84$ ($\ge 0.84$), which",
      r"keep confidence scores $\ge 0.84$, which")]
for a, b in R:
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
