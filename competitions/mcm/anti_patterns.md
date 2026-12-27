# MCM/ICM Anti-Pattern Checklist (anti_patterns)

> 43 operational checks distilled from 85 observed 2022–2025 Outstanding Winner papers, COMAP judging commentaries, and maintainer delivery audits. They are maintainer review heuristics — not official COMAP scoring weights or award predictors. Stage 9 audits every applicable item and records hits with severity, evidence, and disposition.

---

## A. Summary Sheet (High Impact)

### A1. Summary has no traceable quantitative result
- Symptom: "Our model performs well and provides useful policy guidance."
- Risk: 30-second judges cannot verify what the team actually achieved or map answers to prompt tasks.
- Fix: Report headline values with units, scenarios, and baseline comparisons that trace directly to body tables/figures.

### A2. Summary overflows Page 1 or breaks COMAP form
- Symptom: Summary spills onto Page 2, adds a decorative cover page, or omits `Problem Chosen` / `Team Control Number`.
- Risk: Violates COMAP formatting rules and triggers compile-time `\PackageError` in `templates/latex/mcm/main.tex`.
- Fix: Keep title, control number, summary body (~430–520 words observed IQR), and keywords cleanly on Page 1.

### A3. Summary disagrees with the body or saved results
- Symptom: Summary cites an abandoned model variant or numbers from an earlier run before a final parameter fix.
- Risk: Severe credibility loss during judge cross-checking.
- Fix: Draft or reconcile the Summary Sheet last against final `results/` files and body tables.

### A4. Generic or uninformative keywords
- Symptom: Keywords list only "Mathematical Modeling, Optimization, Analysis, Simulation."
- Risk: Fails to signal the domain and implemented methods.
- Fix: Select 3–5 specific keywords combining problem domain, core model class, and validation method.

### A5. Summary merely restates the prompt
- Symptom: More than half of Page 1 paraphrases background information already given by COMAP.
- Risk: Wastes the most valuable page in the paper without communicating methods, answers, or limitations.
- Fix: Compress problem framing to 2–3 crisp sentences and devote ≥75% of Page 1 to approach, quantified results, validation, and takeaway.

---

## B. Assumptions, Notation & Framing

### B1. Unjustified assumptions
- Symptom: "We assume demand grows linearly at 5% per year" with no evidence.
- Risk: Judges view arbitrary assumptions as convenient shortcuts that invalidate conclusions.
- Fix: Pair every assumption with a data, physical, or literature justification plus its affected model scope.

### B2. Bloated or decorative assumption list
- Symptom: 12+ generic assumptions ("All provided data are accurate and reliable") that never enter any equation.
- Risk: Consumes scarce 25-page budget without clarifying mathematical boundaries.
- Fix: Retain only assumptions actively invoked by equations, constraints, or inference; remove filler items.

### B3. Critical hidden assumptions omitted
- Symptom: Model implicitly assumes stationarity, independence, zero friction, or homogeneous agents without stating it.
- Risk: Exposes unacknowledged failure modes during sensitivity and evaluation.
- Fix: Audit every equation and statistical test for implicit premises and surface material ones explicitly.

### B4. Symbol collision across sections
- Symptom: $\alpha$ denotes a decay rate in Section 3 and a significance level or weight in Section 5.
- Risk: Breaks mathematical readability and creates equation-parsing ambiguity.
- Fix: Maintain a single global notation table (`templates/shared/notation_table.md`) and disambiguate with subscripts ($\alpha_{\text{decay}}, \alpha_{\text{sig}}$).

### B5. Missing physical units or dimensions
- Symptom: Variables, parameters, or table columns omit units (`USD`, `MW`, `km/h`, `dimensionless`).
- Risk: Makes dimensional consistency impossible to verify and invites scaling bugs.
- Fix: Declare units in the notation table, axis labels, table headers, and headline Summary results.

### B6. Undefined symbol appears in an equation
- Symptom: Equation introduces $\xi_t$ or $w_{ij}$ without prior or immediate inline definition.
- Risk: Forces judges to guess notation meaning.
- Fix: Define every symbol in the notation table or immediately via `where ... denotes ...`.

---

## C. Model Selection & Substantive Contribution

### C1. Textbook model renamed to fake novelty
- Symptom: Standard AHP, OLS, or GA labeled "Novel Intelligent Adaptive Framework" with no actual mathematical change.
- Risk: Directly violates `qa/algorithm_claim_consistency.json` and triggers judge skepticism.
- Fix: Use honest standard names when unmodified; only use modifiers (`Coupled`, `Robust`, `Hierarchical`) backed by equations, code, and baseline comparison.

### C2. Model class mismatched to task structure
- Symptom: Applying cross-sectional OLS to autocorrelated time series, or unconstrained regression to bounded probability/ranking tasks.
- Risk: Produces invalid inference or infeasible predictions.
- Fix: Match candidate models to output domain, temporal/spatial dependence, constraints, and evaluation metric.

### C3. Candidate pool restricted to one model family
- Symptom: Comparing only BP, MLP, and LSTM without testing an interpretable statistical or physics-based baseline.
- Risk: Cannot justify complexity over simpler alternatives.
- Fix: Include at least one interpretable classical baseline alongside advanced candidates in Stage 3.

### C4. Unsupported hybrid complexity ("model stacking")
- Symptom: Chaining 4 unrelated algorithms without ablation showing each link improves performance.
- Risk: Increases error propagation, runtime, and opacity inside a tight 25-page budget.
- Fix: Keep only components justified by data structure, domain constraints, or measured ablation gain.

### C5. Solver or computational feasibility unverified
- Symptom: Formulating a large-scale non-convex MINLP or high-res PDE that fails to converge within contest time.
- Risk: Forces last-minute unverified approximations or missing outputs.
- Fix: Run a minimal feasibility prototype in Stage 3, logging problem scale, solver status, optimality gap, and runtime.

---

## D. Computation, Code & Reproducibility

### D1. Headline numbers cannot be reproduced from saved artifacts
- Symptom: Numbers in tables or prose differ from `results/` outputs or lack an entry script (`src/run_all.py`).
- Risk: Hard delivery blocker (`reproducibility.json` mismatch).
- Fix: Generate every reported metric programmatically from `src/run_all.py` and trace values to saved JSON/CSV outputs.

### D2. Missing sanity, conservation, or boundary checks
- Symptom: Solver outputs accepted blindly without checking mass/energy balance, budget feasibility, or extreme-case limits.
- Risk: Silently propagates sign errors, unit mismatches, or infeasible schedules.
- Fix: Run and document explicit sanity checks (boundary cases, constraint residuals, known analytical limits).

### D3. Data leakage in statistical or ML pipelines
- Symptom: Scaling, imputation, SMOTE, or feature selection applied to the entire dataset before train/test splitting.
- Risk: Inflates reported $R^2$/AUC and invalidates out-of-sample claims.
- Fix: Fit all data-dependent transforms strictly inside each training fold and use temporal splits for time series.

### D4. Unseeded stochastic runs or single-seed cherry-picking
- Symptom: Monte Carlo, GA, ABM, or ML runs lack fixed seeds or report only one lucky seed.
- Risk: Non-reproducible outputs and understated variance.
- Fix: Fix and record seeds/environment; for stochastic models report multi-seed mean and dispersion (e.g., SD or 90% central interval).

### D5. Missing parameter provenance or data license
- Symptom: Hardcoded magic constants appear in equations without stating whether they are fitted, assumed, or cited from literature.
- Risk: Judges cannot audit where key numerical inputs came from.
- Fix: Consolidate material parameters in a provenance table (`Value | Unit | Source/Role`) and record dataset source/access date.

---

## E. Results, Comparison & Visualization

### E1. Reporting numbers without real-world interpretation
- Symptom: "The objective value reaches 14,820" without explaining what 14,820 means for the decision-maker.
- Risk: Reads like a homework exercise rather than applied mathematical modeling.
- Fix: Translate every key output into domain terms, operational benchmarks, and decision trade-offs.

### E2. Tables without visual synthesis or figures without a job
- Symptom: Dumping raw multi-page tables without plots, or adding decorative 3D pie charts that convey no analytical insight.
- Risk: Lowers communication clarity (`3_communication_clarity` is heavily weighted in MCM).
- Fix: Give every figure a specific analytical role (trend, comparison, Pareto frontier, spatial map, sensitivity, uncertainty band).

### E3. Unreadable or non-self-contained figure captions and layouts
- Symptom: Caption says only "Figure 4: Results"; axis labels are tiny, unitless, or clipped; boxplots omit `n=`.
- Risk: Fails 30-second scannability and visual QA.
- Fix: Write takeaway captions naming variables, conditions, and findings; ensure readable print font, units, colorblind-safe palette, and `n=` on grouped boxplots.

### E4. No apples-to-apples baseline comparison
- Symptom: Reporting model accuracy or cost in isolation, or comparing models on different splits/metrics/objectives.
- Risk: Cannot demonstrate modeling contribution (`4_novel_approach`).
- Fix: Compare against a credible baseline on identical data splits, constraints, and metrics; report both absolute values and relative changes.

---

## F. Sensitivity, Validation & Uncertainty

### F1. Missing sensitivity or robustness analysis
- Symptom: Conclusions rest on estimated parameters or forecasts with no uncertainty test (contrast: 91.8% of observed O-award papers include sensitivity checks).
- Risk: High-severity gap in COMAP judging.
- Fix: Select validation matched to model risk (LHS/Sobol, Monte Carlo, rolling CV, stress scenarios, rank stability).

### F2. OAT-only sensitivity without checking interactions
- Symptom: Perturbing one parameter at a time when parameters clearly interact nonlinearly or share constraints.
- Risk: Misses compounding failure regimes.
- Fix: Add joint multivariate perturbation (LHS/Sobol or scenario combinations) or explicitly justify parameter independence.

### F3. Unrealistic perturbation ranges
- Symptom: Sweeping a tightly measured physical constant by ±90% or a volatile market price by only ±0.5%.
- Risk: Produces meaningless stability claims.
- Fix: Anchor perturbation ranges in historical volatility, measurement error, or literature bounds.

### F4. Qualitative robustness without stability intervals or tipping points
- Symptom: "Figure 7 shows our model is very stable and robust."
- Risk: Fails to tell decision-makers when the model breaks.
- Fix: State exact stability bands (e.g., "optimal policy unchanged for $\pm 12\%$ demand shift; switches at $+18\%$").

---

## G. Cross-Task Coherence & Interdisciplinary Depth

### G1. Disconnected subproblems with broken handoffs
- Symptom: Task 1, Task 2, and Task 3 use inconsistent parameter values, units, or contradictory assumptions.
- Risk: Paper reads like three separate essays stitched together.
- Fix: Maintain explicit upstream-to-downstream handoffs with consistent units and notation; if tasks are genuinely independent, state why rather than faking links.

### G2. Decorative interdisciplinary jargon without modeling mechanism
- Symptom: ICM paper sprinkles sustainability/equity/sociology terms in prose without embedding them in variables, constraints, or utility functions.
- Risk: Judges immediately spot superficial interdisciplinary framing.
- Fix: Encode cross-disciplinary trade-offs directly into measurable indicators, constraints, or stakeholder payoff functions.

---

## H. Evaluation, Limitations & Policy Deliverables

### H1. Generic self-critique ("Weaknesses" fluff)
- Symptom: "Our model is simplified and ignores some real-world factors."
- Risk: Signals lack of critical insight into the model's real failure modes.
- Fix: Name the exact assumption, which conclusion it affects, evidence that revealed it, and a concrete improvement with its data/compute cost.

### H2. Unsupported superlatives or fabricated future gains
- Symptom: "Our model is globally optimal" or "Adding deep learning would improve accuracy by 20%."
- Risk: Directly undermines scientific credibility.
- Fix: Use calibrated verbs (`suggests`, `indicates`, `demonstrates under tested conditions`); cite improvement numbers only from actual experiments.

### H3. Stakeholder Letter/Memo written for the wrong audience or unsupported
- Symptom: Required Memo contains raw LaTeX equations, unexplained acronyms, or policy actions not derived from the model.
- Risk: Fails explicit prompt deliverable requirements.
- Fix: Write in plain stakeholder language, map every recommendation to a model finding, and preserve caveats and review triggers.

### H4. Inferring Letter/Memo requirement from problem letter A–F
- Symptom: Adding an unrequested letter to Problem F, or omitting a required memo in Problem B/D.
- Risk: Wastes precious 25-page space or misses a mandatory requirement.
- Fix: Verify every special deliverable verbatim from the current year's problem statement.

---

## I. Compliance, LaTeX Presentation & Academic English

### I1. Exceeding COMAP's 25-page main-solution limit or burning pages on code dumps
- Symptom: Main solution (including Summary, TOC, Memo, References, Appendix) exceeds 25 pages, or wastes 5+ pages on raw code listings.
- Risk: Disqualification/truncation risk and triggers compile-time `\PackageError`.
- Fix: Budget strictly ≤25 pages via `plan_paper_budget.py --competition mcm`; keep appendix compact and archive full code outside the PDF.

### I2. Unresolved placeholders, broken cross-references, or identity leaks
- Symptom: `??`, `TODO`, `Team #XXXX`, `MATHMODEL_MCM_*`, or school/advisor/student names appear in headers, prose, or PDF metadata.
- Risk: Immediate compliance blocker / disqualification risk under COMAP anonymity rules.
- Fix: Render via fail-closed `render_paper.py`, run `validate_delivery.py` and `package_delivery.py`, and inspect PDF text and metadata.

### I3. Fake flowcharts or cramped/inconsistent LaTeX formatting
- Symptom: Using `tabular` + `\rightarrow` inside a `figure` to fake a flowchart, vertical-bar tables, font <12pt, or missing `Team #<Control Number>` headers.
- Risk: Fails visual QA and mechanical compliance gates (`mcm_flowchart_must_be_real_graphics`, `mcm_font_size_at_least_12pt`).
- Fix: Use real vector graphics (TikZ/SVG/PDF), `booktabs` tables, ≥12pt `article` class, and verified `fancyhdr` headers.

### I4. Unverified citations, mixed styles, or missing AI disclosure
- Symptom: Mixing IEEE and APA styles, hallucinated DOIs/authors, or omitting inline AI citations and the post-25-page `Report on Use of AI`.
- Risk: Violates COMAP AI policy and fails `citation_audit.md` / `mcm_ai_report_after_main_solution`.
- Fix: Verify every reference, maintain one uniform style, cite AI tools per COMAP rules, and append `11_ai_use_report.md` outside the 25-page limit.

### I5. Chinglish, overlong sentences, or stray non-English characters
- Symptom: Direct Chinese-to-English literal translations, 50+ word run-on sentences, or full-width punctuation (`，。；`) leaking into the English PDF.
- Risk: Degrades `3_communication_clarity` and signals rushed translation.
- Fix: Edit for concise active English (15–28 words/sentence), check terminology consistency, and scan `.tex`/`.pdf` for non-ASCII punctuation leaks.

---

## J. Contest Workflow & Collaboration (Stage 0–9)

### J1. Unclear role ownership ("everyone does a bit of everything")
- Symptom: No single owner for modeling rigor, reproducible code, or English narrative & visual integration.
- Risk: Bottlenecks and conflicting symbol/number versions on Day 3–4.
- Fix: Assign clear primary owners and backups in Stage 0 (`decision_log.stages.0.team_roles`).

### J2. Late problem switching without explicit trigger criteria
- Symptom: Switching from Problem A to Problem C on Day 2 without documenting data/feasibility triggers.
- Risk: Burns 30%+ of the 96-hour budget and leaves zero time for sensitivity or polishing.
- Fix: Commit in Stage 1 with explicit pivot criteria recorded in `decision_log.json`.

### J3. Leaving writing, Summary Sheet, and AI report to the final 4 hours
- Symptom: Starting LaTeX assembly and visual QA just before the COMAP upload deadline.
- Risk: Leads to 25-page overflows, broken figures, unverified citations, and skipped human confirmations.
- Fix: Start progressive drafting in parallel by Day 2–3, reserve at least 6–8 hours for integration, 25-page budget tuning, blind review, and PDF QA.

---

## Stage 9 Usage Protocol

- Derive the exact total dynamically from this file (currently **43** indexed checks A1–J3).
- L1 critic and Stage 9 blind reviewers may reference IDs directly (e.g., `"Hit F4: sensitivity plot lacks stability band"`).
- All unresolved high-severity defects block submission (`submission_ready=false`); medium/low items are prioritized by impact and remaining time.
