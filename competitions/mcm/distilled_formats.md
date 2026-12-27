# Distilled Formatting & Presentation Patterns for MCM/ICM

> Answers "how to make equations, figures, tables, citations, and English prose scannable, verifiable, and compliant with COMAP 2027 rules."
> Patterns are distilled from 85 text-extractable 2022–2025 Outstanding Winner papers and COMAP layout requirements; adapt to current-year instructions.

---

## 1. Equation Numbering & Prose Integration

- **Observation**: In 85 O-award papers, numbered equations have `p25=7, p50=17, p75=23` (higher in Problems A, D, E at `p50=20–23`, lower in C/F at `p50=14–15`).
- **Rule**: Number every equation referenced later in the text (`(1), (2), ...` or `(3.1), (3.2)` — pick one scheme and stay consistent). Never dump an isolated formula without introducing its variables beforehand and interpreting its physical/decision meaning afterward.
- **Three prose-link templates**:
  1. `"From Eq. (3), {output} increases monotonically with {parameter}, motivating the capacity bound in Eq. (4)."`
  2. `"Combining Eqs. (5)–(7) yields the closed-form expression in Eq. (8), which reduces the search space to {dimension}."`
  3. `"Eq. (10) defines the multi-objective trade-off, while Eqs. (11)–(13) enforce conservation and resource feasibility."`
- **Units & domains**: Define every new symbol immediately (`where $c_i > 0$ denotes unit cost [USD/unit]`).

---

## 2. Self-Contained Figure & Table Captions

- **Observation**: Observed O-award medians are **13 figures** (`IQR [11, 16]`, Problem A `p50=20`) and **5 tables** (`IQR [3, 8]`, Problem C `p50=7`).
- **Figure caption template**: `Figure N: <What is plotted> across <scenarios/conditions>, showing <key quantitative takeaway> (n = ... where applicable).`
- **Table caption template**: `Table N: <Comparison/Summary object> under <evaluation protocol or units>.`
- **Three good figure captions**:
  1. `Figure 3: Pareto frontier between total abatement cost (USD billion) and emissions reduction (%) under Baseline and Policy B, showing a knee point at 42% reduction.`
  2. `Figure 6: Sobol total-order sensitivity indices ($S_T$) for the five governing parameters across 1,024 LHS samples, identifying decay rate $\alpha$ as the dominant driver.`
  3. `Figure 9: Distribution of daily wait times across three scheduling regimes (boxplots with group sample sizes n = 365 days per regime).`
- **Three good table captions**:
  1. `Table 2: Consolidated model parameters, physical units, baseline values, and provenance sources.`
  2. `Table 5: Out-of-sample 5-fold cross-validation performance (RMSE, MAE, $R^2$) comparing Baseline OLS, Random Forest, and Calibrated XGBoost.`
  3. `Table 7: Policy lever trade-offs across stakeholder groups under ±15% demand perturbation.`
- **Hard visual rules**:
  - Vector formats (`PDF`/`SVG`) or ≥300 DPI `PNG`; readable axis labels (≥9–10pt at final print width) with units; colorblind-safe palettes (Okabe-Ito / Viridis / muted scientific palettes).
  - Real graphics only for flowcharts/architecture diagrams (TikZ, Graphviz, matplotlib/SVG) — **never** `tabular` + `\rightarrow`.
  - Grouped boxplots should display `n=` sample sizes in tick labels, annotations, or captions.

---

## 3. Citations & Reference Formatting

- **Observation**: Observed O-award reference counts have `p25=7, p50=9, p75=12` (`mean=9.9`). Quality and verifiability matter far more than padding to 40 citations.
- **Style**: Use **IEEE** numbered style (`[1]`, `[2, 3]`, `[4]–[6]`) or **APA** author-year style (`(Smith & Lee, 2023)`) consistently throughout; never mix both styles in the same paper.
- **AI tool citations (COMAP 2027)**: Cite AI-assisted content inline where applicable, list AI tools in the References section inside the 25-page solution, and document details in `Report on Use of AI` after page 25.
- **Freshness & verification**: Default to verified `year >= 2000` sources (foundational theorems, historical datasets, and official statutes are valid exceptions documented in `qa/citation_audit.md`). Every reference entry must be cited in the text and verified against real bibliographic metadata.

---

## 4. Typographic Emphasis & Scannability

- **Bold sparingly**: Use `\textbf{...}` for (a) headline quantitative results in the Summary Sheet, (b) inline run-in paragraph leads (`\textbf{Key Finding.}`), and (c) best-performing rows/cells in comparison tables.
- **Do not bold**: Entire paragraphs, generic connectors (`Therefore`, `In conclusion`), or unverified superlatives.
- **Callout boxes / highlight cards**: Optional light-tinted summary boxes for key takeaways or Policy Brief action items are effective, provided text remains ≥12pt and margins remain clean.

---

## 5. Page Layout, Headers & Typography (COMAP 2027)

- **Paper & margins**: US Letter (`letterpaper`), `1 in` margins (`geometry`), `12pt` readable font (`\documentclass[12pt,letterpaper]{article}`).
- **Headers**: Every page uses `fancyhdr` displaying `Team #<Control Number>` (left) and `Page \thepage\ of \pageref{LastPage}` (right). Never put names, school names, or advisor names in headers, footers, or PDF metadata.
- **Spacing & tables**: Use `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) — avoid vertical grid lines (`|c|c|`) in tables. Leave breathing room above/below display equations and floats.
- **English prose discipline**: Active voice, concise sentences (target 15–28 words; split >40-word clauses), consistent US or UK spelling throughout, zero untranslated Chinese characters or punctuation (`，。；：`) in the final English PDF.

---

## 6. Stakeholder Letter / Memo Formatting (Conditional)

When the current prompt explicitly requires a Letter, Memo, or Policy Brief:
- Place it inside the 25-page main solution (typically right before References), clearly separated by a subtle frame or top-rule header (`TO / FROM: Team #<Control Number> / DATE / SUBJECT`).
- Translate technical metrics into stakeholder units (dollars, jobs, response minutes, failure risk) while keeping the exact numbers consistent with the technical body.
- Remove raw LaTeX equation blocks and unexplained acronyms; retain concrete caveats and decision triggers.

---

## 7. Quick-Reference Layout Card

| Element | Recommended Standard | Good Example | Bad Example |
|---|---|---|---|
| Equations | Consistent `(N)` numbering + prose link | `"Substituting Eq. (4) into Eq. (6) yields..."` | `"The equation is shown above."` |
| Figures | Self-contained caption + units + takeaway | `"Figure 4: Forecast RMSE across horizons (1–12 mo), showing 18% error reduction..."` | `"Figure 4: Result."` |
| Tables | `booktabs`, aligned decimals, bold winner | `"Table 3: 5-fold CV comparison (mean ± SD)"` | Vertical grid table with 6 decimal places |
| Citations | Uniform IEEE `[k]` or APA, all verified | `"Following [4], we bound the decay rate..."` | Uncited references or unverified URLs |
| Headers | Control number + page X of Y | `Team #2701234` / `Page 12 of 25` | `Team #XXXX` or school name |
| Emphasis | Scannable leads & key numbers | `"\textbf{Finding 1:} Cost drops by \textbf{14.2%}..."` | Entire bold paragraph |

---

## 8. Good vs. Bad English Academic Phrasing

- **Good (calibrated)**: `"Under ±15% fuel-price perturbation, Policy B maintains net cost within $4.2\%$ of the baseline optimum (Figure 8)."`
- **Bad (promotional)**: `"Our revolutionary model proves that Policy B is completely optimal and always robust."`
- **Good (causal caution)**: `"The regression indicates a positive association ($\beta = 0.34, p < 0.01$); causal attribution requires exogenous variation."`
- **Bad (overclaiming)**: `"Regression proves that X directly causes Y."`

---

## 9. Cross-Reference & Figure-Text Coupling Templates

- `"As illustrated in Figure 5, the trajectory stabilizes after $t = 18$ months, corroborating the analytical equilibrium in Eq. (9)."`
- `"Table 4 compares our coupled model against two baselines on identical holdout splits, confirming a $12.4\%$ RMSE reduction without sacrificing feasibility."`
- `"Combining Table 6 and Figure 10 shows that parameter $\gamma$ accounts for $61\%$ of output variance ($S_T = 0.61$)."`

---

## 10. Pre-Submission Format Audit Checklist

- [ ] Page 1 is strictly the Summary Sheet; body begins on Page 2.
- [ ] Every page displays `Team #<Control Number>` and `Page X of Y` with zero `MATHMODEL_MCM_*` or `XXXX` placeholders.
- [ ] Readable body font is ≥12pt; zero overfull hbox clipping or overlapping figure labels.
- [ ] Every figure and table is explicitly referenced in prose, carries units, and has a takeaway caption.
- [ ] Zero vertical-bar ugly tables, zero `tabular + \rightarrow` fake flowcharts, zero stray non-English characters.
- [ ] Main solution is ≤25 pages; `Report on Use of AI` starts cleanly after the main solution.
