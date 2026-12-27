# Distilled Model Naming Patterns for MCM/ICM

> A model name compresses **domain object + mathematical mechanism + real modification**.
> Never manufacture "novelty" by slapping adjectives (`Improved`, `Novel`, `Hybrid`, `Adaptive`) onto an unmodified textbook algorithm. Every modifier in a model name MUST trace directly to an equation, code implementation, and baseline/ablation comparison in the paper. When a standard formulation fits the prompt cleanly, use its honest standard name.

---

## 1. Continuous & Dynamical Systems (Typical Problem A / E)

- **Coupled Nonlinear ODE System with Time-Varying Forcing**
- **Spatial-Temporal Advection-Diffusion PDE Model**
- **Two-Stage Thermal-Electrochemical State-Space Model**
- **Stochastic Lotka-Volterra / SEIR Dynamical System with Carrying-Capacity Feedback**
- **Physics-Informed Parameterized Dynamical Model (RK4 / Adaptive BDF Solver)**
- **Energy-Balance Differential Model with Regime-Switching Thresholds**

## 2. Discrete Optimization & Scheduling (Typical Problem B / D)

- **Multi-Objective Mixed-Integer Linear Programming (MO-MILP) with $\varepsilon$-Constraint Pareto Front**
- **Two-Stage Stochastic Programming Model with Scenario Reduction**
- **Robust Min-Max Optimization under Polyhedral Uncertainty Sets**
- **Lagrangian-Relaxation Integer Programming with Feasibility Recovery**
- **Time-Window Constrained Routing Optimization (VRPTW) with Adaptive Large Neighborhood Search**
- **Bi-Level Optimization Model for Infrastructure Siting and User Equilibrium**

## 3. Data Insights, Statistical Learning & Time Series (Typical Problem C)

- **Leakage-Free Gradient Boosted Trees (XGBoost / LightGBM) with SHAP Attribution**
- **Hierarchical Bayesian Regression with Partial Pooling and Posterior Predictive Checks**
- **Seasonal Decomposition + SARIMA-Residual Hybrid Forecasting Model**
- **Regularized Survival / Cox Proportional Hazards Model with Time-Varying Covariates**
- **Panel Fixed-Effects / Difference-in-Differences Causal Estimation Model**
- **Conformal-Prediction Calibrated Ensemble for Uncertainty Intervals**
- **Attention-Weighted LSTM / Temporal Fusion Forecasting Model (with Classical Baseline Ablation)**

## 4. Operations Research & Network Science (Typical Problem D)

- **Weighted Multi-Layer Complex Network with Cascade-Failure Propagation**
- **Minimum-Cost Multi-Commodity Network Flow Model with Capacity Disruption**
- **Dynamic PageRank / Betweenness-Guided Critical Node Identification Model**
- **Continuous-Time Markov Chain / $M/M/c$ Queuing Network Simulation**
- **Community-Detection Coupled Epidemic/Information Diffusion Graph Model**
- **Resilience-Triangle Recovery Optimization on Interdependent Infrastructure Graphs**

## 5. Sustainability, Environmental & Multi-Criteria Evaluation (Typical Problem E / F)

- **Combined Subjective-Objective Weighting (AHP–Entropy / CRITIC–TOPSIS) Evaluation Index**
- **System Dynamics Stock-and-Flow Sustainability Model with Policy Feedback Loops**
- **Coupled Ecological-Economic Optimization with Carbon/Resource Caps**
- **Spatial Raster Cellular Automata / Land-Use Transition Model**
- **Lifecycle Cost-Benefit & Carbon-Payback Valuation Model**
- **Entropy-Calibrated Grey Relational Sustainability Assessment**

## 6. Policy, Socio-Technical & Strategic Modeling (Typical Problem F / B)

- **Evolutionary Game-Theoretic Equilibrium Model for Multi-Stakeholder Adoption**
- **Agent-Based Simulation (ABM) with Bounded Rationality and Social-Network Spillover**
- **Multi-Stakeholder Utility & Equity-Weighted Policy Optimization Model**
- **Stackelberg Leader-Follower Regulatory Incentive Model**
- **Scenario-Tree Risk Matrix & Real-Options Policy Valuation Framework**

## 7. Uncertainty Quantification & Validation Wrappers (Cross-Problem)

- **Latin Hypercube Sampling (LHS) Joint Perturbation & Sobol Variance Decomposition**
- **Block-Bootstrap Confidence Interval & Stress-Test Validation Suite**
- **Monte Carlo Epistemic/Aleatoric Uncertainty Propagation Framework**

---

## Naming Evidence Index Table

| Domain Family | Example Model Name | Modifiers Requiring Proof | Mandatory Evidence in Main Text |
|---|---|---|---|
| Continuous | Coupled Nonlinear ODE with Time-Varying Forcing | Coupled, Nonlinear, Time-Varying | Coupling terms, forcing data source, numerical solver tolerance, equilibrium/stability check |
| Continuous | Energy-Balance PDE with Regime Switching | Regime Switching | Explicit switching threshold, boundary conditions, grid-independence check |
| Discrete | MO-MILP with $\varepsilon$-Constraint Pareto Front | Multi-Objective, $\varepsilon$-Constraint | Objective definitions, constraint matrix, exact solver status/gap, Pareto knee selection |
| Discrete | Two-Stage Stochastic Program with Scenario Reduction | Two-Stage, Stochastic | First- vs second-stage variables, scenario probabilities, Value of Stochastic Solution (VSS) |
| Data/ML | Leakage-Free XGBoost with SHAP Attribution | Leakage-Free, SHAP | Split/fold discipline (preprocessing inside fold), baseline comparison, SHAP stability |
| Data/ML | Hierarchical Bayesian Regression | Hierarchical, Bayesian | Prior specification, MCMC convergence ($\hat{R}$, ESS), posterior predictive check |
| Data/ML | SARIMA-Residual Hybrid Forecast | Residual Hybrid | Exact residual handoff, rolling-origin CV vs standalone SARIMA and ML baselines |
| Network/OR | Multi-Layer Network Cascade Model | Multi-Layer, Cascade | Inter-layer coupling matrix, failure threshold, attack/disruption scenarios |
| Network/OR | Min-Cost Multi-Commodity Flow | Multi-Commodity | Node conservation, arc capacities, solver optimality status, bottleneck analysis |
| Sustainability | Combined AHP–Entropy–TOPSIS Index | Combined, Subjective-Objective | Consistency ratio ($CR < 0.1$), entropy formula, weight fusion rule, rank sensitivity |
| Sustainability | Stock-and-Flow System Dynamics Model | Stock-and-Flow, Feedback | Causal loop diagram, calibrated rate equations, historical backtest fit |
| Policy | Evolutionary Game Multi-Stakeholder Model | Evolutionary, Multi-Stakeholder | Payoff matrix, replicator dynamics, Jacobian ESS stability analysis |
| Policy | Agent-Based Policy Simulation (ABM) | Agent-Based, Bounded Rationality | Agent state/update rules, parameter calibration, multi-seed ensemble bands |
| Validation | LHS + Sobol Variance Decomposition | Joint Perturbation, Sobol | Parameter distributions/ranges, sample size $N$, first-order $S_i$ and total-order $S_{Ti}$ |

---

## Naming Discipline Rules

1. **Zero phantom modifiers**: Delete `Improved`, `Adaptive`, `Dynamic`, `Robust`, or `Hybrid` unless the paper defines the exact mathematical mechanism, implements it in code, and compares it against the unmodified standard baseline.
2. **Consistency lock (`qa/algorithm_claim_consistency.json`)**: The model name in the Summary Sheet, section headings, equations, Python/R scripts, solver logs, and figure legends must match identically.
3. **Acronym clarity**: Spell out every custom acronym once on first appearance (e.g., *Equity-Weighted Policy Optimization (EWPO)*) and avoid stacking more than 2–3 acronyms in one paper so judges do not lose track.
