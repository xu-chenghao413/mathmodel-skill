# MCM/ICM High-Quality Submission Patterns (Evidence-Layered v1.1)

This file records actionable modeling and writing priors grounded in real Outstanding Winner observations without masquerading historical habits as official COMAP rules. Evidence hierarchy:

1. **Current-year COMAP official instructions & problem statement**: hard rules;
2. `current_rules.md`: verified COMAP 2027 official baseline and links;
3. `references/mcm_2027_compliance.md`: maintainer stricter delivery policy layered above the COMAP baseline;
4. `empirical.json`: aggregate descriptive percentiles from 92 observed 2022–2025 Outstanding Winner PDFs across Problems A–F (85 text-extractable).

Empirical percentiles are anomaly detectors and writing priors — never award guarantees or fixed word/figure quotas.

---

## 1. Summary Sheet: One-Page Complete Result Map

Across 85 observed Outstanding Winner papers, the Summary Sheet averages **470 English words** (`IQR [431, 520]`) with **4 keywords** (`IQR [3, 4]`), and `82.4%` hit at least 3 of 5 functional anchors. A 30-second judge reads Page 1 to verify:

```text
Problem Stakes & Decomposition → Implemented Models (by Task) → Headline Quantified Answers (with Units & Baselines) → Sensitivity/Validation Bounds → Actionable Takeaway & Limitation
```

Mandatory checks:
- Strictly **1 page** (enforced at compile time by `\PackageError` in `templates/latex/mcm/main.tex`);
- Write the Summary Sheet **last**, after every model, figure, and table is frozen;
- Every number on Page 1 must trace to a specific table, figure, equation, or saved result file;
- State at least one concrete validation check and one honest boundary condition;
- Replace every `MATHMODEL_MCM_*` token (`Problem Chosen`, `Team Control Number`, `Title`, `Keywords`).

---

## 2. Page Budget: Unified 25-Page Ceiling + Excluded AI Report

Unlike CUMCM's separate appendix bucket, COMAP counts **everything except `Report on Use of AI`** inside the 25-page limit (`p25=25, p50=25, p75=25` across 85 O-award papers). Track four clean buckets in `qa/page_structure_audit.json`:

- `summary_pages == 1` (Page 1, counted inside 25);
- `main_body_pages` (Body + conditional Letter/Memo + References, counted inside 25);
- `appendix_pages` (Compact reproducibility material, 0–4 pages, counted inside 25);
- `main_solution_pages = summary_pages + main_body_pages + appendix_pages <= 25` (maintainer target band **22–25 pages**, hard floor 20);
- `ai_report_pages` (`Report on Use of AI`, appended after the main solution and **excluded** from the 25-page ceiling).

Always run `scripts/plan_paper_budget.py --competition mcm` before drafting Stage 8. Protect the Summary Sheet, core models, visual evidence, sensitivity analysis, and any required Memo/Letter; compress decorative TOCs, textbook background, and raw code dumps first.

---

## 3. Adaptive Content Allocation (No Equal Split Across Tasks)

Allocate pages inside the core section according to:
- Decision importance and prompt weight;
- Scenario/dataset complexity;
- Mathematical derivation and algorithmic depth;
- Substantive modeling contribution and baseline/ablation evidence;
- Validation burden and downstream reuse.

Do not split pages evenly across unequal tasks. If Task 2 reuses Task 1's calibrated parameters or equilibrium state, state the exact upstream reference and spend pages on the new mechanism and trade-offs rather than re-deriving equations.

---

## 4. Shortest Sufficient Evidence Chain per Subproblem

```text
Task Objective & Evaluation Metric
→ Data Provenance / Key Variables / Supported Assumptions
→ Problem-Specific Mathematical Formulation
→ Solver / Algorithm, Parameters & Random Seed
→ Quantitative Results & Self-Contained Figures/Tables
→ Baseline Comparison, Validation & Sensitivity Range
→ Real-World Interpretation & Failure Boundary
```

Observed O-award medians are **13 figures** (`IQR [11, 16]`, Problem A `p50=20`), **5 tables** (`IQR [3, 8]`, Problem C `p50=7`), and **17 numbered equations** (`IQR [7, 23]`, Problems A/D/E `p50=20–23`). Every figure must do a real analytical job (mechanism, trajectory, Pareto trade-off, sensitivity, error distribution) with a self-contained caption stating axes, units, and takeaway.

---

## 5. Substantive Contribution vs. "Renaming Novelty"

Judges reward **design necessity backed by comparison**, not buzzword stacking. Valid contribution types logged in `analysis/novelty_ledger.json`:
- Problem representation or coupled multi-scale formulation (e.g., linking physical dynamics with economic/policy feedback);
- Domain mechanism translated into explicit constraints, state transitions, or utility functions;
- Leakage-free statistical/ML pipeline with interpretable attribution (e.g., SHAP, partial pooling, conformal intervals);
- Principled baseline comparison or ablation proving why each added component is needed;
- Actionable sensitivity/tipping-point insights that change a stakeholder decision.

A well-justified classical model (ODE, MILP, Bayesian regression, AHP–Entropy–TOPSIS) outperforms an unverified "Novel Hybrid Deep Adaptive Metaheuristic." Never use unsupported superlatives (`first ever`, `proves conclusively`, `vastly superior`).

---

## 6. Algorithm–Math–Code–Solver–Result Consistency Gate

Every model/method must pass `qa/algorithm_claim_consistency.json` with **zero blocking mismatches**:

```text
Paper Name → Equations/Pseudocode → Source File & Function → Hyperparameters/Seed
→ Solver/Run Log (status, optimality gap, runtime, CV split) → Reported Tables/Figures → Baseline/Ablation
```

Immediate blockers:
- Claiming global optimality from a heuristic without an exact MILP/enumeration benchmark or optimality gap;
- Performing data normalization, imputation, or feature selection before train/test splitting (data leakage);
- Reporting numbers in the Summary Sheet or Memo that disagree with the main body or saved `results/` artifacts;
- Naming an algorithm variant (e.g., "Adaptive NSGA-II") whose adaptation is absent from the code.

---

## 7. Risk-Matched Validation & Sensitivity (91.8% O-Award Signal)

Sensitivity/robustness appears in **78/85 (91.8%)** of observed Outstanding Winner papers (`100%` in Problem B, `93%` in Problems A & E). Match validation to the model's actual failure risk:
- **Continuous/Dynamical (A, E)**: parameter perturbation (LHS/Sobol), equilibrium stability, step-size/grid-independence check, historical backtest;
- **Discrete/Network Optimization (B, D)**: constraint feasibility audit, exact vs heuristic gap, multi-seed stability, disruption/stress scenarios;
- **Data/ML (C)**: rolling-origin or grouped k-fold CV, calibration, residual diagnostics, bootstrap uncertainty intervals;
- **Policy (F)**: multi-stakeholder trade-off stress tests, weight-perturbation rank stability (Kendall's $\tau$ / Spearman's $\rho$), tipping-point analysis.

Always quantify **both** the stable operating range and the **failure threshold** where the recommended policy/decision changes.

---

## 8. Conditional Stakeholder Deliverables (Memo / Letter / Brief)

Observed in `27.1%` of O-award papers (`F: 50%, B: 40%, D: 40%, E: 20%, A: 7%, C: 7%`), strictly following prompt instructions:
- **Never hardcode** a memo/letter from problem letter A–F; verify the current prompt verbatim.
- Write in the stakeholder's language (plain English, zero raw equation dumps, concrete actions with costs/benefits/timelines).
- Every quantitative claim in the Memo must match the technical solution identically, preserving key caveats and policy-revisit triggers.

---

## 9. Compact Reproducibility Inside 25 Pages

Only `16.5%` of observed O-award papers include a standalone Appendix inside the 25-page ceiling (`40%` in Problem D, `6.7%` in Problem C). Best practice:
- Consolidate parameter provenance, data sources/licenses, solver environment, random seeds, and compact pseudocode inside 1–2 pages (or inline tables) so third parties can verify claims without wasting 5 pages on raw code listings;
- Archive complete runnable code (`src/run_all.py`), `requirements.txt`, and `qa/reproducibility.json` in the internal `02_复现与源码留档/` delivery folder.

---

## 10. COMAP AI Disclosure & Verification

Observed `Report on Use of AI` presence rose from `0%` (2022–2023) to `30.4%` (2024) and `39.3%` (2025). When using this skill:
- Cite AI-assisted material inline where applicable and list AI tools in the References section inside the 25-page solution;
- Generate `paper_workspace/11_ai_use_report.md` via `scripts/render_ai_usage.py --competition mcm` or `scripts/build_ai_disclosure.py --competition mcm` so it appends cleanly after Page 25 as `Report on Use of AI`;
- Record tool/model/version, stage, purpose, prompt/output summary (or non-conversational disclosure), manual modifications, and independent verification;
- Keep all three human confirmation gates (`team_led_core_modeling_confirmed`, `human_ai_review_confirmed`, `anonymity_confirmed`) explicitly confirmed by the team before submission.

---

## Related Files

- Official & maintainer compliance: `references/mcm_2027_compliance.md` & `current_rules.md`
- Aggregate measurements: `empirical.json` & `empirical_notes.md`
- Distilled guides: `distilled_structures.md`, `distilled_formats.md`, `distilled_naming.md`
- Writing & final review: `references/stage_08_writing.md`, `references/stage_09_review.md`, `anti_patterns.md`
