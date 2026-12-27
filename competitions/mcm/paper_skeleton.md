# MCM/ICM Paper Skeleton (COMAP 2027 Electronic Baseline)

> The complete main solution must stay within **25 pages** (Summary Sheet, body, optional TOC, conditional Letter/Memo, references, and compact appendix combined), in English, with readable type of at least **12 pt**. `Report on Use of AI` follows after the main solution and is **excluded** from the 25-page limit. Official rules in `current_rules.md` always prevail; maintainer stricter gates live in `references/mcm_2027_compliance.md`.
> **Detailed Stage 8 workflow, prompts, and QA checks live in `references/stage_08_writing.md`.**

---

## Adaptive Page Budget Accounting (Four Buckets)

Before drafting Stage 8, run `scripts/plan_paper_budget.py --competition mcm` and write `analysis/page_budget.json`. Do not invent fixed equal page counts per subproblem:

| Bucket | Counting Rule | Gate / Target |
|---|---|---|
| Summary Sheet | PDF Page 1 (counted inside 25p) | Hard gate: strictly **1 page** (compile-time `\PackageError`) |
| Main Body | Page 2 through References (incl. conditional Letter/Memo) | Dynamically budgeted; front matter minimal, core models 55%–70% |
| Compact Appendix | Essential reproducibility material (counted inside 25p) | Compact (`0–4` pages; `compact_reproducibility`, no raw code dump) |
| **Main Solution Total** | `summary_pages + main_body_pages + appendix_pages` | **COMAP hard cap ≤ 25** (maintainer target 22–25; compact floor 20) |
| Report on Use of AI | Starts cleanly after main solution | Excluded from 25-page limit; no page cap (`11_ai_use_report.md`) |

Empirical percentiles from 85 text-extractable 2022–2025 Outstanding Winner papers live in `empirical.json` and `empirical_notes.md` (median main solution = 25 pages, median English words = 6,769, median figures = 13).

---

## Workspace Contract (`paper_workspace/*.md` → `render_paper.py --competition mcm` → `templates/latex/mcm/main.tex`)

| File | Content | Heading Rule |
|---|---|---|
| `01_abstract.md` | Summary Sheet body (written last) | No top-level heading (`main.tex` supplies Summary Sheet banner) |
| `02_problem_restate.md` | Introduction, background, restatement, and modeling roadmap | Owns `# 1. Introduction` |
| `03_analysis.md` | Problem analysis, decomposition, and cross-task dependency | Owns `# 2. Problem Analysis and Technical Framework` (or merges with §1) |
| `04_assumptions.md` | Supported assumptions with justifications & impact scope | Owns `# 3. Assumptions and Justifications` |
| `05_notation.md` | Global nomenclature / symbols table with units | Owns `# 4. Notations` |
| `06_models.md` | Subproblem formulations, solvers, results, baseline comparisons, and any required Memo/Letter | Owns `# 5. Model Development, Solution, and Results` |
| `07_sensitivity.md` | Validation, multivariate sensitivity (LHS/Sobol/MC), robustness intervals, failure thresholds | Owns `# 6. Sensitivity and Robustness Analysis` |
| `08_evaluation.md` | Strengths, weaknesses (affected conclusions + costs), transferability, conclusions | Owns `# 7. Strengths, Weaknesses, and Conclusions` |
| `09_references.md` | Verified IEEE/APA references including required AI-tool citations | Owns `# References` |
| `10_appendix.md` | Compact reproducibility material within the 25-page ceiling | Owns `# Appendix` |
| `11_ai_use_report.md` | COMAP `Report on Use of AI` outside the 25-page limit | No top-level heading (`main.tex` supplies `\section*{Report on Use of AI}`) |

---

## Skeleton Outline

```text
[Page 1 — MCM/ICM Summary Sheet]
Problem Chosen: <A–F>   Team Control Number: <Control Number>
Title: <Concise, informative title>
Summary: <4–5 crisp paragraphs covering problem → models → quantified results → validation → takeaway>
Keywords: <3–5 domain + method + validation keywords>

# 1. Introduction
## 1.1 Problem Background
## 1.2 Restatement of the Problem
## 1.3 Our Work and Modeling Roadmap   [Figure 1: Vector workflow diagram]

# 2. Assumptions and Notations
## 2.1 Assumptions and Justifications  <Each assumption + evidence + scope>
## 2.2 Notations                       <booktabs table: Symbol | Description | Unit>

# 3–5. Subproblem Models, Solvers, and Results  (Allocated via page_budget.json)
## Problem 1: <Name consistent with equations, code, and solver log>
### Model Formulation  <Decision variables, objective, governing equations/constraints>
### Algorithm and Parameterization  <Solver, calibration, seed>
### Results, Baseline Comparison, and Interpretation  <Figures + Tables + domain meaning>
## Problem 2: <Explicitly reference upstream outputs when coupled>
## Problem 3+: <Do not fabricate coupling when tasks are independent>

# 6. Validation, Sensitivity, and Robustness Analysis
## 6.1 Parameter Uncertainty and Perturbation Design  <Realistic bounds from data/literature>
## 6.2 Global / Multivariate Sensitivity Results        <Sobol/LHS/MC + tornado/band plots>
## 6.3 Stability Range and Failure Thresholds           <Quantify when decision flips>

# 7. Strengths, Weaknesses, and Generalization
## 7.1 Evidence-Backed Strengths
## 7.2 Weaknesses, Affected Conclusions, and Mitigation Costs
## 7.3 Transferability and Generalization Conditions

[Conditional: Memorandum / Letter / Policy Brief — ONLY if current prompt requires it]
TO / FROM: Team #<Control Number> / DATE / SUBJECT
<Plain-English findings + prioritized evidence-backed actions + caveats & revisit triggers>

# References
<Verified IEEE or APA entries + inline-cited AI tools>

# Appendix (Compact Reproducibility — Inside 25 Pages)
<Data provenance, consolidated parameter table, compact pseudocode / entry command, seeds>

[Page 26+ — Report on Use of AI (Excluded from 25-Page Limit)]
<Generated by render_ai_usage.py or build_ai_disclosure.py --competition mcm>
```

---

## Relation to Other Competition Pack Files

| Section / Need | Corresponding File |
|---|---|
| Summary Sheet & Memo | `abstract_template.md` |
| Empirical benchmarks | `empirical.json` & `empirical_notes.md` |
| Section blueprints | `distilled_structures.md` |
| Formatting & captions | `distilled_formats.md` |
| Model naming taxonomy | `distilled_naming.md` |
| Writing patterns | `winning_patterns.md` |
| English phrasing | `phrase_bank.md` |
| Final 43-item audit | `anti_patterns.md` |
| COMAP 2027 compliance | `references/mcm_2027_compliance.md` & `current_rules.md` |
