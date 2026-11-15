# Flag 2, Step 4: note for the submission (draft)

Date: 2026-11-13. Every statement below is backed by `MATH_FLAG_DIAGNOSIS.md` or `STEP2_FIX_REPORT.md`; the basis is listed at the end. The note says nothing about how the checker works or whether its report is wrong, because that has not been verified.

## Version for the cover letter

> **Note on mathematical notation.** The manuscript uses Greek letters as mathematical variables, following common practice in the field: λ for loss weights, η for learning rates, θ for model parameters, γ and τ for thresholds, and α, β, ρ, σ and μ for other quantities defined in the text. Several of these carry Latin subscripts, for example λ_d, η_head, θ_base and γ_conf. In the text layer of the PDF a symbol and its subscript are stored without a space between them, so an automated text-integrity check may report such symbols as tokens that mix Greek and Latin characters. All Greek characters in the manuscript are mathematical symbols typeset in math mode; the running text, captions and tables contain no Greek characters outside mathematical expressions. The LaTeX source is provided and contains ASCII characters only.

## Short version for a comment field

> The manuscript uses Greek letters (λ, η, θ, γ, τ, α, β, ρ, σ, μ) as mathematical variables, several with Latin subscripts (e.g. λ_d, η_head). A text-integrity check may report these as mixed-script tokens. All Greek characters are math-mode symbols; none occurs in running text. The LaTeX source contains ASCII characters only.

## Before you use it

1. **Keep the last sentence only if you submit the LaTeX source.** If you upload the PDF alone, delete "The LaTeX source is provided and" and start the sentence with "The LaTeX source contains".
2. **Use it only if you choose Option A** in `NOTATION_OPTIONS.md`. Under Option B the list of symbols would change.
3. **The note covers the Greek symbols only.** It does not mention the `ffi` ligature or the large operators. If you submit the Tectonic PDF, those two text-layer faults are still in it (8 words and 26 glyphs), and the note does not explain them. If you submit the pdfLaTeX PDF they are absent from the body of the paper, apart from three accents inside Fig. 4.
4. I left out the count of 69 tokens on purpose. It depends on the extraction tool, and the checker's own count is unknown.

## Basis for each statement

| Statement | Verified by |
|---|---|
| Ten Greek letters are used, with the meanings given | Diagnosis, section 5: 98 characters, 10 letters, each traced to its source line |
| Several carry Latin subscripts | Diagnosis, section 2.1 and Appendix E |
| Symbol and subscript are stored without a space | Diagnosis, section 2.1: 69 tokens, same result in PyMuPDF and pdfminer.six, and in both the Tectonic and pdfLaTeX builds |
| A check "may report" them | Stated as a possibility only. That the checker did so is not confirmed (diagnosis, section 3) |
| All Greek characters are math-mode symbols; none in running text, captions or tables outside math | Diagnosis, section 2.5: every Greek character is in a math font; 0 text-mode Greek commands in the source |
| The source contains ASCII characters only | Diagnosis, section 2.5: 0 non-ASCII bytes in the 34 source files scanned. The new `cmex-tounicode.tex` is also ASCII |
