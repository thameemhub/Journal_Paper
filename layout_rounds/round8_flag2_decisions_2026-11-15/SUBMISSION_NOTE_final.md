# Flag 2: note for the submission (final, 2026-11-15)

The wording of the note is unchanged from `round7_math_flag_2026-11-13\SUBMISSION_NOTE.md`. Only the points under "Before you use it" are updated for the decisions of 2026-11-15 (Greek symbols kept; pdfLaTeX PDF submitted).

## Version for the cover letter

> **Note on mathematical notation.** The manuscript uses Greek letters as mathematical variables, following common practice in the field: λ for loss weights, η for learning rates, θ for model parameters, γ and τ for thresholds, and α, β, ρ, σ and μ for other quantities defined in the text. Several of these carry Latin subscripts, for example λ_d, η_head, θ_base and γ_conf. In the text layer of the PDF a symbol and its subscript are stored without a space between them, so an automated text-integrity check may report such symbols as tokens that mix Greek and Latin characters. All Greek characters in the manuscript are mathematical symbols typeset in math mode; the running text, captions and tables contain no Greek characters outside mathematical expressions. The LaTeX source is provided and contains ASCII characters only.

## Short version for a comment field

> The manuscript uses Greek letters (λ, η, θ, γ, τ, α, β, ρ, σ, μ) as mathematical variables, several with Latin subscripts (e.g. λ_d, η_head). A text-integrity check may report these as mixed-script tokens. All Greek characters are math-mode symbols; none occurs in running text. The LaTeX source contains ASCII characters only.

## Before you use it

1. **Keep the last sentence only if you submit the LaTeX source.** If you upload the PDF alone, delete "The LaTeX source is provided and" and start the sentence with "The LaTeX source contains".
2. **Submit the pdfLaTeX PDF**, `main_ijprai_rewritten_pdflatex_2026-11-15.pdf` in this folder. Its text layer has no ligature form, no unmapped glyph, no replacement character and no invisible character, so the Greek symbols are the only item the note has to explain.
3. The note says nothing about how the checker works or whether its report was wrong. Its pages, count and characters were never supplied, so that has not been verified.
4. The count of tokens is left out on purpose. It depends on the extraction tool (69 in PyMuPDF, 72 in pdfminer.six).
