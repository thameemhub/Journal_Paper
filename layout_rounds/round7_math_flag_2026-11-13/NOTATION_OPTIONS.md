# Flag 2, Step 3: notation options (decision for the author, nothing applied)

Date: 2026-11-13. Follows `MATH_FLAG_DIAGNOSIS.md` and `STEP2_FIX_REPORT.md`.

## What is left after Step 2

69 tokens in which a Greek letter and Latin letters form one word in the text layer. They are the same 69 in the Tectonic and the pdfLaTeX build, because they come from the notation and not from the engine.

| Token form | Count | Source construct |
|---|---|---|
| `λd` | 22 (one as `λd=10`) | `\lambda_d` |
| `λt` | 16 | `\lambda_t` |
| `θbase` | 5 | `\theta_{\mathrm{base}}` |
| `ηhead`, `ηbody`, `ηbase` | 5, 4, 2 | `\eta_{\mathrm{head}}` and so on |
| `γconf` | 4 | `\gamma_{\mathrm{conf}}` |
| `αc` | 2 | `\alpha_c` |
| `βEMA`, `ρbase` | 1, 1 | `\beta_{\mathrm{EMA}}`, `\rho_{\mathrm{base}}` |
| `fθ`, `fθ∗`, `∇θL...`, `M(θ)`, `Mstudent(θ∗)` | 7 tokens in all | `f_\theta`, `\nabla_\theta`, `\mathcal{M}(\theta)` |

Whether these 69 are what the checker counted is not confirmed. Its pages, count and characters have not been supplied.

## Option A. Leave all notation as it is (recommended)

**Visible effect:** none. No equation, sentence, table, figure or caption changes.

**Option A keeps the paper's content intact.**

These are standard symbols in this field: `λ` for loss weights, `η` for learning rates, `θ` for model weights, `γ` and `τ` for thresholds, `σ` and `µ` for standard deviation and mean. A reader expects them. The source types them as LaTeX commands in math mode, and the source files contain no non-ASCII character, so no letter was substituted by hand.

**If a flag remains on correct mathematical notation, it is a false positive, and a human reviewer can dismiss it** by looking at the page: each flagged token is a Greek variable with its subscript. The note drafted in `SUBMISSION_NOTE.md` says this in neutral terms.

What Option A does not do: it does not change what an automatic checker reports.

## Option B. Rename specific symbols to Latin letters or words

**Visible effect:** every renamed symbol changes wherever it appears: in equations, running text, captions, Algorithm 1, table cells and inside figure graphics.

The replacements below are examples only. You would choose the names.

| Symbol | Example replacement | Uses in source | Where it would change | Blocked by a rule? |
|---|---|---|---|---|
| `λ_d`, `λ_t` | `w_d`, `w_t` | 38 | Introduction; Sec. 4 (11 lines, including Eq. 18 and the captions of Fig. 2 and Fig. 8); Eq. 22; Sec. 8 (3 lines and Table 11); Sec. 11; the graphics of Fig. 6b and Fig. 8 | **Yes.** `λ_d = 10` is a cell of Table 11, which is protected |
| `θ`, `θ*`, `θ_base` | `w`, `w*`, `w_base` | 19 | Sec. 3 (2 lines); Sec. 4 (2 lines); Algorithm 1 (7 lines); the graphics of Fig. 8 and Fig. 10 | No |
| `η_head`, `η_body`, `η_base`, `η` | `r_head`, `r_body`, `r_base`, `r` | 12 | Sec. 4 (2 lines); Algorithm 1 (2 lines); Sec. 6 (3 lines, including Eq. 21); Sec. 8 | No |
| `γ_conf`, `γ*_conf`, `γ*` | `t_conf`, `t*_conf` | 11 | Sec. 3 (including Eq. 9); Sec. 4 and the Fig. 10 caption; Sec. 6; Sec. 9; Sec. 10 and the Fig. 17 caption; the Fig. 17 graphic | **Yes.** The note of Table 12 is protected |
| `σ` | `s` or the word "std" | 7 | Sec. 4; Sec. 5; Sec. 6; Sec. 7 (2 lines) | **Yes.** Table 9 (cell "Std (σ)" and the note) is protected |
| `µ` | `m` or the word "mean" | 2 | Sec. 5 | **Yes.** Table 9 (cell "Mean (µ)") is protected |
| `τ` | `t` | 3 | Sec. 3, one sentence | No |
| `β`, `β_EMA` | `b`, `d_EMA` | 3 | Sec. 4; Sec. 6 (2 lines) | No |
| `α_c` | `g_c` | 2 | Sec. 4; Sec. 6 | No |
| `ρ_base` | `R_base` | 1 | Sec. 3, one sentence | No |

Total: 98 uses in 10 section files and 4 figure sources.

**Consistency work it would need:**

1. Every use in text, equations, captions and Algorithm 1 changed together, and checked against the list in Appendix E of the diagnosis.
2. Four figure PDFs rebuilt (Fig. 6b, Fig. 8, Fig. 10, Fig. 17), each with a before/after comparison as in the Flag 1 fix.
3. A check for collisions with letters already in use. The paper already uses `m` (margin), `s` (scale), `t` (iteration), `b` (box, batch index), `K`, `N`, `B`, `L`, `C`, `H`, `W`, `S`, `D`, `p`, `f` and `c`. Several of the example names above collide (`m`, `s`, `t`, `b`), so the real choice of names is harder than the table suggests.
4. Your approval to open Tables 9, 11 and 12, which rule 3 keeps byte-identical. Without it, `λ`, `γ`, `σ` and `µ` cannot be renamed consistently. Those four cover 58 of the 98 uses, including the two most frequent tokens.
5. The value-integrity script and the layout checks rerun, since the widths of formulas change.

**What Option B costs:** the paper departs from the notation of the work it adapts and of the field, which makes it harder to compare with the original method and may itself draw a reviewer's comment. A partial rename (only the symbols outside protected tables) would leave `λd` and `λt` in place, which are 38 of the 69 tokens (`λd` 22, `λt` 16).

**What Option B does not guarantee:** that the flag disappears. That depends on what the checker counted, which is not known.

## Recommendation

**Option A.** The remaining tokens are legitimate mathematical symbols. Renaming them changes the paper's content to satisfy a tool whose finding has not been confirmed, and the most frequent symbols could not be renamed without opening protected tables.

If the checker's details later show that it counted something else (the ligature or the unmapped operators), the pdfLaTeX build from Step 2 already removes those from the body of the paper, and Option B would not have helped.

## Your decision

- [ ] A. Leave all notation as it is.
- [ ] B. Rename. If so: which symbols, which names, and whether Tables 9, 11 and 12 may be opened.
