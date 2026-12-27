# Distilled Structural Patterns for MCM/ICM

> Grounded in aggregate measurements of 85 text-extractable 2022–2025 Outstanding Winner papers (`empirical.json` / `empirical_notes.md`, out of 90 sampled across Problems A–F), paired with COMAP 2027 baseline rules (`current_rules.md`) and `winning_patterns.md`.
> These observations describe recurring structural patterns in high-scoring papers; they are not official COMAP mandates or award guarantees.

---

## 0. Overall Paper Blueprint (25-Page Unified Budget)

- Across 85 observed Outstanding Winner papers, the median main solution occupies **25 pages** (`p25=25, p50=25, p75=25, mean=24.9`), with `p50=7` main sections (`IQR [5, 8]`) and `p50=18` subsections (`IQR [16, 22]`).
- Standard narrative flow:
  `Summary Sheet (Page 1) → 1. Introduction (Background, Problem Restatement, Literature/Overview, Our Work) → 2. Assumptions & Notations → 3..k. Subproblem Models, Solvers, Results & Interpretation → k+1. Sensitivity & Robustness Analysis → k+2. Strengths, Weaknesses & Future Work → [Conditional Memo/Letter] → References → [Compact Appendix] → [Report on Use of AI (outside 25p)]`
- What separates strong submissions is not adding decorative sections, but keeping every task closed along one auditable chain: `question → formulation → solver/data → quantified result → validation → decision takeaway`.

---

## 1. Summary Sheet (Page 1 — Non-Negotiable Gateway)

| Metric | p25 / p50 / p75 |
|---|---|
| Summary English words | 431 / 470 / 520 |
| Full-paper English words | 6044 / 6769 / 7593 |
| Functional anchors hit (out of 5) | 3 / 3 / 4 |
| Keywords count | 3 / 4 / 4 |

- **Functional roles**: (1) Problem context & core challenge; (2) Decomposition & named, implemented models; (3) Decision-relevant quantified results with units & baselines; (4) Sensitivity/validation range & failure boundary; (5) Actionable conclusion or stakeholder recommendation.
- **Organization**: Write the Summary Sheet **last**. Fill Page 1 cleanly (typically 4–5 crisp paragraphs plus bolded key figures or a compact highlight list), leaving zero overflow onto Page 2 (`\PackageError` enforced in `templates/latex/mcm/main.tex`).
- **Anti-pattern check**: (1) Restating the prompt without stating answers; (2) Listing model buzzwords without results; (3) Citing numbers that disagree with the body; (4) Leaving `MATHMODEL_MCM_*` or `XXXX` placeholders.

---

## 2. Introduction & Problem Analysis

- **Subsections**: `1.1 Problem Background` / `1.2 Restatement of the Problem` / `1.3 Our Work & Modeling Framework` (with a clean vector architecture diagram showing inputs, submodels, coupling arrows, and outputs).
- **Paragraph order**: Contextualize the real-world stakes in 1 concise paragraph → translate the prompt into explicit numbered tasks → present the unified technical roadmap diagram and explain why subproblems are coupled or decoupled.
- **Budget discipline**: Keep Introduction to 1.5–2.5 pages. Do not spend 4 pages summarizing background literature before writing a single equation.
- **Anti-pattern check**: (1) Copy-pasting the COMAP prompt verbatim; (2) Including a 1-page decorative TOC when the paper is already tight on the 25-page ceiling; (3) Drawing a framework diagram that does not match the actual sections that follow.

---

## 3. Assumptions, Justifications & Notation

- **Empirical signal**: `87.1%` of observed O-award papers include an explicit Nomenclature/Notation table; `55.3%` place Assumptions in a dedicated early section (the remainder introduce task-specific assumptions inline before each submodel).
- **Subsections**: `2.1 Assumptions and Justifications` (each assumption paired with a 1–2 sentence *Justification* grounded in physics, data, or literature + *Scope/Impact*) → `2.2 Notations` (a compact booktabs table listing `Symbol | Description | Unit` for core global symbols; local symbols defined inline on first use).
- **Anti-pattern check**: (1) Unjustified assumptions ("We assume it is linear"); (2) Unused assumptions that never enter an equation; (3) Symbol collisions across subproblems; (4) Missing units.

---

## 4. Model Development, Solution & Results (Core — 55%–70% of Main Solution)

| Metric | p25 / p50 / p75 |
|---|---|
| Main sections | 5 / 7 / 8 |
| Subsections | 16 / 18 / 22 |
| Figures | 11 / 13 / 16 |
| Tables | 3 / 5 / 8 |
| Numbered equations | 7 / 17 / 23 |

- **Subproblem rhythm**: For each task `Qi`, follow `Task Formulation & Data Prep → Mathematical Model (Variables, Objective, Constraints / Governing Equations) → Algorithm & Parameterization → Quantitative Results & Visual Evidence → Baseline Comparison & Physical/Policy Interpretation`.
- **Adaptive page allocation**: Run `scripts/plan_paper_budget.py --competition mcm` before drafting. Never split pages evenly across unequal tasks; give the flagship modeling task the largest share and condense downstream reuse tasks via explicit cross-references (`Using $x^*$ from Section 3.3...`).
- **Anti-pattern check**: (1) Equations dumped without prose interpretation; (2) Skipping baseline/ablation comparison; (3) Reporting raw solver numbers without real-world meaning; (4) Fabricating cross-task links when tasks are independent.

---

## 5. Validation, Sensitivity & Robustness Analysis

- **Empirical signal**: `88.2%` have a dedicated Sensitivity/Robustness section, and `91.8%` (78/85) perform explicit perturbation, Sobol, LHS, Monte Carlo, or stress-test checks.
- **Subsections**: `Parameter Uncertainty & Perturbation Design → Multivariate / Global Sensitivity (Sobol, LHS, or Monte Carlo) → Quantitative Stability Bounds → Tipping Points & Failure Regimes`.
- **Paragraph order**: Justify realistic perturbation ranges from data or domain literature → run joint/multivariate perturbations when parameters interact → plot sensitivity indices/tornado/band plots → state the exact stability interval and the threshold where the recommended decision flips.
- **Anti-pattern check**: (1) Single-parameter OAT only without justifying parameter independence; (2) Unrealistic ±500% sweeps; (3) Claiming "our model is robust" without a numeric tolerance band.

---

## 6. Strengths, Weaknesses & Model Generalization

- **Empirical signal**: `82.4%` of O-award papers include an explicit Strengths & Weaknesses / Model Evaluation section (`93.8%` in Problem F, `92.9%` in Problem A).
- **Paragraph order**: 3–4 evidence-backed strengths tied to specific metrics/baselines → 2–3 candid weaknesses naming the *exact assumption*, the *affected conclusion*, and a *concrete mitigation with computational/data cost* → transfer/generalization conditions (only where shared mechanisms exist).
- **Anti-pattern check**: (1) Generic fluff ("Our model is accurate and practical"); (2) Vague weaknesses ("Some factors were ignored"); (3) Fabricated improvement percentages ("would increase accuracy by 15%").

---

## 7. Conditional Stakeholder Deliverable (Memo / Letter / Policy Brief)

- **Empirical signal**: Present in `27.1%` overall (`F: 50%, B: 40%, D: 40%, E: 20%, A: 7%, C: 7%`) — driven strictly by whether the current prompt explicitly asks for one.
- **Structure (1–2 pages inside the 25-page limit, placed before References)**:
  `Header (To / From: Team #XXXX / Date / Subject) → Executive Opening (Why this matters now) → Key Findings in Plain English (no unexplained equations) → Prioritized Action Plan (with quantified impact & trade-offs) → Triggers to Revisit Policy & Caveats`.
- **Anti-pattern check**: (1) Writing a memo when the prompt did not request one; (2) Copying raw LaTeX equations into a non-technical letter; (3) Making policy claims unsupported by the technical sections.

---

## 8. References, Compact Appendix & Report on Use of AI

- **References (`p25=7, p50=9, p75=12`)**: Quality and verification beat inflated citation counts. Include inline citations and reference entries for any AI tools used, per COMAP policy.
- **Compact Appendix (`16.5%` presence inside 25 pages)**: Only include what is needed to verify claims within the 25-page budget (parameter provenance table, compact pseudocode, key diagnostic table). Never burn 6 pages on raw Python boilerplate — archive full runnable code in `02_复现与源码留档/`.
- **Report on Use of AI (outside 25-page limit)**: Appended via `11_ai_use_report.md` after `\clearpage`, documenting tool/model/version, purpose, stage, key prompt/output summaries (or non-conversational disclosure), and human verification.

---

## 9. Problem A–F Structural Profiles (Measured from 85 O-Award Papers)

| Problem | Measured p25 / p50 / p75 | Typical Structural Emphasis | Key Pitfall to Watch |
|---|---|---|---|
| **A (Continuous, n=14)** | Words 6044/6766/7020; Figs 18/20/21; Eqs 16/20/23 | Governing ODE/PDE → numerical scheme → phase/trajectory plots → parameter sensitivity | High figure density (median 20); avoid cluttered multi-curve plots without clear legends |
| **B (Discrete, n=15)** | Words 5434/6947/7424; Figs 11/12/15; Eqs 1/18/21 | Combinatorial/MILP/multi-objective formulation → heuristic/exact solver → Pareto trade-offs → 100% sensitivity | Verify exact optimality or gap vs baseline; never claim heuristic is globally optimal |
| **C (Data Insights, n=15)** | Words 5340/6299/7525; Figs 12/13/15; Tables 5/7/9 | EDA & leakage-free preprocessing → statistical/ML/time-series models → SHAP/feature attribution → out-of-sample CV | Highest table count (median 7); prevent data leakage in scaling/imputation/splits |
| **D (OR / Network, n=10)** | Words 6106/6352/6770; Figs 10/12/16; Eqs 5/23/28 | Graph/network topology → flow/centrality/queuing/OR model → disruption simulation → compact appendix (40%) | Highest equation median (23); verify graph node/edge units and conservation constraints |
| **E (Sustainability, n=15)** | Words 6542/7146/7788; Figs 11/13/16; Eqs 15/23/29 | Multi-criteria index (AHP/Entropy/TOPSIS) coupled with ecological/climate dynamics → scenario projection | Avoid purely subjective weights; couple MCDA with physical or economic dynamics |
| **F (Policy, n=16)** | Words 6549/7720/8560; Figs 11/13/16; Memo 50% | Stakeholder trade-off framework → quantitative policy simulation → equity/cost-benefit metrics → Policy Brief/Memo | Highest word count (median 7720); keep policy claims grounded in measurable model levers |

---

## 10. Reusable Section Blueprint Cards

### Summary Sheet
- **Opening**: `"To address {decision/phenomenon} under {key constraint}, we develop an integrated {framework}..."`
- **Middle**: One concise sentence per major task linking `method → quantified result (with unit/baseline) → validation`.
- **Closing**: Decision takeaway + one honest condition under which recommendations must be recalibrated.

### §1 Introduction & Roadmap
- **Opening**: Real-world motivation grounded in verified data/context → explicit numbered problem objectives.
- **Visual anchor**: Figure 1 = unified modeling workflow diagram (TikZ or vector SVG/PDF, never ASCII/tabular arrows).

### §2 Assumptions & Notation
- **Pattern**: `Assumption k: {statement}. Justification: {data/physics/literature basis}. Impact: {what happens if relaxed}.`
- **Notation**: Compact 3-column `booktabs` table (`Symbol | Definition | Unit`).

### §3–5 Subproblem Modeling
- **Pattern**: `Problem Formulation → Mathematical Equations → Algorithm / Calibration → Results & Figures → Baseline Comparison & Takeaway`.
- **Transition**: Explicitly cite upstream outputs (`Taking the optimal schedule $u^*$ from Section 3.2...`).

### §6 Sensitivity & Robustness
- **Pattern**: `Uncertainty Sources → Perturbation Design (LHS/Sobol/MC) → Quantified Stability Band → Critical Failure Threshold`.

### §7 Evaluation & Conditional Memo
- **Pattern**: Evidence-backed Strengths → Failure-mode Weaknesses with mitigation costs → Transfer boundaries → (if required) plain-English Memo/Letter.

---

## 11. Structural Self-Check (Stage 8 → Stage 9)

1. Does Page 1 contain **only** the complete Summary Sheet, with zero overflow to Page 2?
2. Does the entire main solution (Summary + Body + Memo/Letter + References + Compact Appendix) stay strictly **≤ 25 pages**?
3. Can a 30-second judge trace the chain `Summary number → Figure/Table → Equation → Saved artifact` without dead ends?
4. Is every section contributing evidence rather than filling space?
5. Is `Report on Use of AI` cleanly separated after the 25-page main solution?
