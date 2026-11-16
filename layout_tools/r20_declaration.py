"""Round 20 Stage 3: author-approved AI-use declaration and Tools Used item (1) in manuscript_r20_DRAFT."""
import os
ROOT = r'C:\Journal_Paper'
p = os.path.join(ROOT, r'manuscript_r20_DRAFT\sections_rewritten\13_declarations.tex')
s = open(p, 'rb').read().decode('utf-8')
R = [(r'''During the preparation of this work, the authors used Claude and Perplexity AI for LaTeX manuscript formatting, code typesetting, bibliographic cross-referencing, and linguistic proofreading. All experimental design, model implementation, training, evaluation, interpretation, and technical writing were performed exclusively by the human authors, who take full institutional and scientific responsibility for the publication contents. In accordance with journal authorship criteria, AI tools cannot be listed as co-authors.''',
      r'''During the preparation of this work, the authors used Claude (Anthropic) to edit and rewrite portions of the manuscript text for clarity and style, to redraw the architecture and pipeline diagrams, to write scripts that generate and check tables, and to support LaTeX formatting. Perplexity AI was used for targeted literature search and bibliographic verification. The AI tools did not design experiments, implement or train models, or produce the experimental results. The authors reviewed and edited all content and take full responsibility for the publication. In accordance with journal authorship criteria, AI tools are not listed as authors.'''),
     (r'''(1)~Claude (Anthropic) for LaTeX formatting assistance and proofreading;''',
      r'''(1)~Claude (Anthropic) for editing and rewriting portions of the manuscript text, redrawing diagrams, writing table-generation and checking scripts, and LaTeX formatting assistance;''')]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'wb').write(s.encode('utf-8'))
print('declaration inserted')
