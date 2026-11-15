# Step 0: skills discovery and safety (report only, draft of 2026-11-15)

Nothing was installed, downloaded or run in this step. The only commands I ran were folder listings, file reads and checks that a module can be imported. I read the candidate skills online without installing them.

## Result in brief

1. **No installed skill can redraw these figures as you require.**
   - `diagram-design` is the only diagram skill installed, and it does not fit this job. It reads draw.io, Excalidraw, Mermaid and PlantUML; our figures are TikZ.
   - It writes HTML, SVG and PNG, not PDF.
   - Its fonts come from Google Fonts, not Latin Modern.
   - Its method is to merge or drop nodes to keep a diagram sparse, and every redraw ships a "fidelity ledger" of what was dropped. That conflicts with your rule that content is frozen.
2. **The job is already covered by tools in the project that are not skills.** These are the portable TeX Live with TikZ and pdfLaTeX, the Latin Modern fonts, and the `cmap`/`glyphtounicode` text mapping. Our existing Python checks (PyMuPDF) cover text layers, renders and grayscale. This is how Figs. 2-4, 8, 10, 11 and 17 were last built. It gives vector PDF, embedded Latin Modern and live text.
3. **No candidate skill is needed.** The only low-risk one is `tikz-diagrams-guide` (instructions only, MIT). It adds nothing we lack. I do not recommend installing anything.

## 1. What is installed

From `~\.claude\plugins\installed_plugins.json`, `~\.claude\skills\`, and the skills offered in this session. I could not run `/plugin` or `/skills` myself; those are commands you type. The folder listings give the same information.

### Plugins

| Plugin | Version | Publisher, licence | What it does | Relevant here |
|---|---|---|---|---|
| `claude-hud` | 0.15.2 | jarrodwatts (GitHub), marketplace `claude-hud` | Status line in the terminal (context, tool activity) | No |
| `diagram-design` | 2.6.164 (commit `f6db0de`, installed 2026-11-13) | Cathryn Lavery, MIT, github.com/cathrynlavery/diagram-design | Editorial diagrams as self-contained HTML with inline SVG; 50 diagram types; imports other diagram formats; exports SVG and PNG | Partly (section 2) |

### Commands of `diagram-design` (all read)

| Command | What it does | Reads | Writes | Runs | Network |
|---|---|---|---|---|---|
| `doctor` | Read-only environment check | plugin files | nothing | local Python checks | no |
| `export-diagram` | HTML to `.svg` and/or `.png` | one diagram `.html` | `.svg`, `.png` next to the source | `export_svg.py` (pure Python); `export_png.py` (Playwright with headless Chromium) | SVG output contains a Google Fonts `@import` unless `--system-fonts`; the PNG render loads Google Fonts |
| `import-drawio` | Redraw a draw.io file in the plugin's style | `.drawio`, `.drawio.xml`, `.xml`, `.drawio.png`, `.drawio.svg` | `.html` (and SVG/PNG via export) | `drawio_extract.py` (local parsing) | output HTML loads Google Fonts |
| `import-excalidraw` | Same for an Excalidraw scene | `.excalidraw`, `.excalidraw.json` | same | `excalidraw_extract.py` | same |
| `import-mermaid` | Same for Mermaid | `.mmd`, `.mermaid`, Markdown with mermaid blocks | same | `mermaid_extract.py` | same |
| `import-plantuml` | Same for PlantUML sequence and class diagrams | PlantUML files | same | `plantuml_extract.py` | same |
| `profile` | Save or load a brand profile (colours, fonts) | `.diagram-design` marker, profile files | profile files | none | no |

**The `diagram-design` skill itself** (`SKILL.md`, 32 KB). It writes diagrams as HTML with inline SVG.

- **Fonts:** Instrument Serif, Geist and Geist Mono, loaded from fonts.googleapis.com by default. `PRIVACY.md` states this. A "system fonts" option exists.
- **Sizes:** in pixels, on canvases such as `doc-inline` (960 × 600).
- **Density:** it caps density, at most 12 nodes for "balanced" and 24 for "faithful". Its stated philosophy is "the highest-quality move is usually deletion".
- **First-use gate:** before the first diagram it asks to customize its style guide.
- **QA scripts:** `self_check.py` and `verify_geometry.py` check the HTML output only.

### Skills in `~\.claude\skills\`

| Skill | What it does | Relevant |
|---|---|---|
| `find-skills` | Finds and **installs** skills through `npx skills add` | Not to be used without your approval, because it installs |
| `humanizer` | Rewrites prose | No |

### Other skills offered in this session (built in)

`dataviz` (charts), `artifact-design` and `artifact-diagramming` (web pages), `anthropic-skills:pdf` (reading and manipulating PDFs), `docx`, `pptx`, `xlsx` and others. None draws TikZ or produces journal figures. The `pdf` skill could read text layers, but our PyMuPDF scripts already do that.

### Marketplaces configured

`claude-plugins-official` (Anthropic), `claude-hud`, `diagram-design`. I searched the official catalog for LaTeX, TikZ, diagram, figure, SVG, PDF, draw.io, Excalidraw, contrast and accessibility. No plugin there draws scientific figures. The nearest are `miro` (online whiteboard, needs an account) and `canva`. Both are external services, so I don't recommend them.

### Tools already in the project or on this computer (not skills; nothing new)

| Tool | Status | Use |
|---|---|---|
| Portable TeX Live 2026 (`working\pdflatex_portable`), pdfLaTeX, TikZ/PGF, `standalone`, `lmodern`, `cmap`, `glyphtounicode` | present, used since round 7 | vector PDF figures with embedded Latin Modern and live text |
| Tectonic | present | second build of the paper |
| Python with PyMuPDF 1.27 | present | text-layer scans, renders, grayscale renders, measurements |
| Python Playwright 1.44 with Chromium 1117 | present (not installed by me in this project) | could print an HTML diagram to PDF; not used so far |
| Latin Modern OpenType fonts (34 `lmroman` files in the TeX tree) | present | would let an HTML route use the paper's font locally |
| Inkscape, rsvg-convert, cairosvg, draw.io desktop | **not present** | (an SVG-to-PDF converter would be needed for an SVG route) |

## 2. What each part of the job needs, and who covers it

| Need | Installed skill that covers it | Without a skill |
|---|---|---|
| Read the current figures | **none.** No skill reads TikZ or PDF figures. `diagram-design` reads draw.io, Excalidraw, Mermaid, PlantUML only, and our figures are none of these | I read the TikZ sources directly |
| Restyle with content frozen | **none fully.** `diagram-design` restyles, but its detail levels merge or drop nodes (Fig. 2 has 14 blocks plus labels; "balanced" allows 12), and its look (serif titles, mono labels, coral accent) is a web style, not a journal style | a shared TikZ style (`figstyle.tex` already exists) |
| Clean diagram at a chosen size | `diagram-design`, in pixels on web canvases | TikZ at exact millimetres (5 in = 127 mm text width) |
| Vector PDF with live text and embedded fonts | **none.** `export-diagram` makes SVG and PNG only | pdfLaTeX (TikZ route), or Chromium print-to-PDF of the HTML (HTML route; untested, see Step 2) |
| Font matching the paper (Latin Modern) | **none.** `diagram-design` uses Geist/Instrument Serif; it can be set to other fonts through a profile, but only web or system fonts | pdfLaTeX uses Latin Modern natively |
| Figure QA: text size, hidden text, clipping, text layer | `diagram-design` checks its own HTML only | our existing PyMuPDF checks (used in rounds 4, 7, 8, 12) |
| Colour contrast and grayscale check | **none** | a short local script: grayscale render with PyMuPDF and luminance differences between colour roles (no install) |
| TikZ helper | **none** | not needed |

## 3. Candidates found (none installed, none run)

| Candidate | Publisher, source | Version or date, licence | What it does | Runs | Network | Risk | My view |
|---|---|---|---|---|---|---|---|
| `canvas-design` | Anthropic, github.com/anthropics/skills/tree/main/skills/canvas-design | repo commit 2026-11-14; Apache-2.0 | Art posters and visual pieces as PDF or PNG from a "design philosophy" | no scripts named | tells the agent to "download and use whatever fonts are needed" | downloads fonts from an unnamed source | **Not suitable.** Artistic output, not technical figures |
| `pdf` | Anthropic, github.com/anthropics/skills/tree/main/skills/pdf | repo commit 2026-11-14; Apache-2.0 (LICENSE has an unfilled copyright line) | Guide to reading, merging, splitting and filling PDFs | inline snippets: pypdf, pdfplumber, reportlab; CLIs pdftotext, qpdf, pdftk; `pip install pytesseract pdf2image` for OCR | none | needs packages and CLIs we do not have | **Not needed.** Already offered in this session as `anthropic-skills:pdf`; PyMuPDF covers our checks |
| `tikz-diagrams-guide` | Wentor AI, github.com/wentorai/research-plugins (`skills/writing/latex/tikz-diagrams-guide`) | repo commit 2026-06-19; MIT | Guide to TikZ diagrams: styles, flowcharts, standalone export | instructions and LaTeX code only (SKILL.md); no commands | none | low | **Optional, low value.** Safe, but adds general TikZ advice we already apply |
| `latex-drawing-guide` | Wentor AI, same repo (`skills/writing/latex/latex-drawing-guide`) | repo commit 2026-06-19; MIT; content taken from github.com/xinychen/awesome-latex-drawing (licence not checked) | TikZ and PGFPlots examples | instructions only | none | low; third-party content of unchecked licence | **Not recommended** (licence of the source unclear, and not needed) |
| `new-diagram` | Pedro H. C. Sant'Anna, github.com/pedrohcgs/claude-code-my-workflow (`.claude/skills/new-diagram`) | MIT; date not visible | Scaffolds a TikZ diagram from snippets, checks, compiles with xelatex, reviews in a loop | `python3 scripts/check-tikz-prevention.py` (not read), `xelatex`, `pdf2svg`, `rm -f *.aux *.log ...` in the output folder | none stated | **writes to `/tmp`; deletes build files in the output folder; depends on repo files and a reviewer agent I did not read; uses xelatex, not pdfLaTeX** | **Not recommended** |
| `thesis-figure-skill` | 0xe1337 (skills.sh listing) | not read | TikZ plus draw.io academic figures (page in Chinese) | not read | not read | unknown | Not assessed; I would need to read its files first |

For the last three community skills I read the SKILL.md only, not the other files in their folders.

## 4. My recommendation for Step 2 (not a decision)

- **Install nothing.** The TikZ route needs no new skill or package.
- **The HTML route needs nothing installed either,** but it is untested. It would mean drawing in `diagram-design`, then printing to PDF with the Playwright and Chromium already on this computer, with Latin Modern loaded from the local TeX tree instead of Google Fonts. The skill does not document this; I would have to build and test it. Its content-reduction rules would have to be overridden for every figure.
- **Approvals I would need for the HTML route:**
  1. running `diagram-design`'s scripts;
  2. running Playwright/Chromium;
  3. no Google Fonts requests. The default templates make them, so I would switch to local fonts.

**Stopped here. Nothing was installed or run. Waiting for your decision on the candidates, and your approval to start Step 1 (figure inventory).**

## Sources

- [anthropics/skills (GitHub)](https://github.com/anthropics/skills)
- [anthropics/skills, canvas-design SKILL.md](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md)
- [anthropics/skills, pdf SKILL.md](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md)
- [wentorai/research-plugins, tikz-diagrams-guide](https://github.com/wentorai/research-plugins/blob/main/skills/writing/latex/tikz-diagrams-guide/SKILL.md)
- [wentorai/research-plugins, latex-drawing-guide](https://github.com/wentorai/research-plugins/blob/main/skills/writing/latex/latex-drawing-guide/SKILL.md)
- [pedrohcgs/claude-code-my-workflow, new-diagram](https://github.com/pedrohcgs/claude-code-my-workflow/blob/main/.claude/skills/new-diagram/SKILL.md)
- [thesis-figure-skill listing](https://www.skills.sh/0xe1337/thesis-figure-skill/thesis-figure-skill)
- [Search listing for canvas-design (playbooks.com)](https://playbooks.com/skills/anthropics/skills)
- [TikZ skill registry listing (claudskills.com)](https://claudskills.com/skills/tikz-diagrams-guide/)
