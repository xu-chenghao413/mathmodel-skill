# MCM/ICM Summary Sheet & Conditional Deliverable Template

> `01_abstract.md` contains only the Summary body text; `templates/latex/mcm/main.tex` supplies the COMAP Summary Sheet banner, `Problem Chosen`, `Team Control Number`, `Title`, `Keywords`, and a compile-time `\PackageError` guard ensuring Page 1 never overflows. Confirm current-year COMAP instructions before rendering.

## What Page 1 (Summary Sheet) Must Communicate

A 30-second judge reading only Page 1 should immediately see:

1. **Problem stakes & scope**: what decision or phenomenon is modeled under which constraints;
2. **Task decomposition & implemented models**: which specific methods solve each subproblem and why they fit;
3. **Traceable headline results**: quantified answers with physical units, baselines, and pointers to body tables/figures;
4. **Validation & robustness bounds**: how the model was stress-tested and where the recommendation breaks down;
5. **Decision takeaway**: actionable implications (and transfer/recalibration conditions).

Across 85 text-extractable 2022–2025 Outstanding Winner papers, Summary Sheet length has `p25 / p50 / p75 = 431 / 470 / 520` English words (`mean = 452`) and `3–4` keywords. Treat these as anomaly checks, never rigid quotas.

## Fillable Summary Sheet Scaffold

```text
To address {decision or phenomenon} under {key constraints and data scope}, we decompose the
problem into {subproblems and coupling}, reflecting {core structural mechanism}.

For {Task 1}, we formulate {implemented model name and objective} and solve it via {solver/algorithm},
obtaining {headline result A + value + unit + baseline comparison}. Building on {upstream output
and section reference}, {Task 2} incorporates {new mechanism/constraint} to yield {headline result B
+ value + unit}. For {remaining tasks}, we apply {method} and evaluate trade-offs across {scenarios}.

Validation via {LHS/Sobol joint perturbation / rolling-origin CV / exact baseline comparison} shows
that {primary metric or policy} remains within {quantified stability band} across {realistic parameter
range}, whereas {failure condition or tipping point} reverses {affected conclusion}.

These findings support {specific actionable recommendation} (summarized in plain language in our
{Memo/Letter}, if required). Applying the framework to {new context} requires recalibrating
{parameters/data} and re-checking {key assumption}.
```

*(Keywords are injected into `\textbf{Keywords:}` via `decision_log.paper_metadata.keywords` or `--keywords`; do not duplicate them inside `01_abstract.md`.)*

## Conditional Stakeholder Letter / Memo

Include a stakeholder deliverable **only** if the current year's problem statement explicitly asks for one. Place it in the main solution before `References` and budget it inside the 25-page ceiling unless the official prompt states otherwise.

```text
**MEMORANDUM**
**TO:** {Named Decision-Maker or Stakeholder Role}
**FROM:** Team #{Control Number}
**DATE:** {Contest Date}
**SUBJECT:** {Action-Oriented Subject Line}

{One crisp paragraph framing why this decision matters now, in stakeholder terms.}

Our quantitative analysis of {scope and data} points to {plain-English headline finding}.
We recommend the following prioritized actions:

1. **{Action 1}** — {Expected quantified impact, timeline, and trade-off in plain language.}
2. **{Action 2}** — {Expected quantified impact, timeline, and trade-off in plain language.}
3. **{Action 3 (only if evidence-backed)}** — {Expected impact and resource requirement.}

**Conditions and Review Triggers:** These recommendations assume {material assumption}. Revisit
the plan if {measurable trigger} exceeds {threshold}, which shifts {affected outcome}.

Sincerely,
Team #{Control Number}
```

## Final Verification Checklist

- [ ] Page 1 contains strictly the Summary Sheet with zero overflow to Page 2;
- [ ] `Problem Chosen`, `Team Control Number`, `Title`, and `Keywords` placeholders are replaced;
- [ ] Every headline number agrees with the final body tables, figures, and `results/` artifacts;
- [ ] Method names match equations, code, and `qa/algorithm_claim_consistency.json`;
- [ ] At least one concrete validation check and one failure boundary appear on Page 1;
- [ ] Conditional Memo/Letter matches the exact current prompt (neither omitted nor added unrequested);
- [ ] Zero student, advisor, or school identity leaks anywhere;
- [ ] AI tools are cited/disclosed under COMAP rules and `11_ai_use_report.md` is appended after Page 25.
