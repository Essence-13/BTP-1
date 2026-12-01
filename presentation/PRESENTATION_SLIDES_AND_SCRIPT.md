# B.Tech. Project -- 1 Presentation Deck & Speaker Script (50 Slides: 40 Main + 10 Annexures)

**Project Title**: Benchmarking Parametric, Bayesian, and Machine Learning Estimators for Congestion Analysis in Impatient Queueing Systems  
**Presentation Deck**: 50-Slide Single-Column Academic Beamer PDF (`presentation/presentation.pdf`, source `presentation/presentation.tex`, `Boadilla` + `seahorse` theme with pure-black typography)  

**Context**: B.Tech. Project -- 1 — Semester 7, Academic Year 2026–27  
**Target Duration**: 25–27 Minutes Presentation (Slides 1–40) + 3–5 Minutes Committee Q&A (supported by Annexures A.1–A.10 on Slides 41–50)  
**Team**: Sachin Kumar Sah (2023UMA0234), Nishchay Chaudhary (2023UMA0226)  
**Supervisor**: Dr. Nitin | **Department of Mathematics, Indian Institute of Technology, Jammu**  
**Core Benchmark Study**: Ammar, Das, & Al Harbi (*Applied Soft Computing*, 2025, ASOC 114495) | **Textbooks**: Ross (2014), Gross et al. (2008)

---

## Slide-by-Slide Summary & Speaker Script (Slides 1–50)

### Slide 1: Title Slide (0:00 – 0:30)
> *"Good afternoon, respected committee members and Dr. Nitin. We are Sachin Kumar Sah and Nishchay Chaudhary from the Department of Mathematics, Indian Institute of Technology, Jammu. Today we present our B.Tech. Project -- 1 on benchmarking parametric, Bayesian, and machine learning estimators for congestion analysis in impatient queueing systems."*

### Slides 2–4: Introduction, Core Contributions & Real-World Motivation (0:30 – 2:15)
* **Slide 2**: Problem Statement & Real-World ER Triage Example ($\rho = \lambda/\mu$, joining probability $b_n = \frac{1}{n+1}$, estimating latent $\rho$ strictly from observable counts $\{x_1, \dots, x_n\}$).
* **Slide 3**: Core Study Contributions (Ammar et al., 2025): comparative evaluation across classical, Bayesian, and ML methods; ML accuracy/robustness claims; Bayesian SELF robustness; practical applicability.
* **Slide 4**: Motivation & Real-World Applications (preventing $\frac{\rho}{1-\rho}$ blow-up in ERs, call centers, toll plazas, and cloud gateways).
> *"In an emergency room facing 8 potential patients per hour and treating 10, crowded-room balking leaves arrivals unrecorded, hiding true clinical pressure. Because standard patient $M/M/1$ queues blow up as $\rho \to 1$, understanding and benchmarking estimators under $b_n = \frac{1}{n+1}$ is vital."*

### Slides 5–9: Queue Model Formulation, State-Wise Balance & Simple Stability Proof (2:15 – 6:00)
* **Slides 5–7**: Three-step queue formulation in plain language: clean notation $\{N(t)\}, S_k, X(t), p_n(t), P_n$ (Slide 5), balking rule $b_n = \frac{1}{n+1}$ and effective rates $\lambda_n = \frac{\lambda}{n+1}$ (Slide 6), and simple everyday operating rules including steady-state sampling / equilibrium regime (Slide 7, without redundant citations).
* **Slide 8**: Color TikZ state-transition diagram and forward probability-rate equations via $(t, t+h]$ balance.
* **Slide 9**: Equilibrium proof ($X \sim \text{Poisson}(\rho)$) via state-wise flow balance ("fix state $n$, equate Flow In = Flow Out" inductively + $\sum P_n = 1$) followed immediately by the **simple proof of unconditional stability**: as $n$ increases, $\lambda_n = \frac{\lambda}{n+1}$ strictly decreases until $\lambda_n < \mu$, so departures outpace arrivals for any finite $\rho < \infty$.
> *"Defining every variable cleanly and keeping operating assumptions in plain words, we trace the birth–death rates and apply state-wise flow balance at each state $n$ to prove $X \sim \text{Poisson}(\rho)$. As congestion $n$ rises, $\lambda_n = \lambda/(n+1)$ drops below $\mu$, guaranteeing stability for all finite $\rho$."*

### Slides 10–12: Discrete-Event Simulation (DES) Validation & Sampling Bridge (6:00 – 7:45)
* **Slide 10**: Explains what DES achieves (simulating physical arrival/balking/departure events *without* hardcoding any Poisson formula) via a clean **TikZ flowchart** from system init and next-event clock through warmup removal to steady-state snapshot verification and i.i.d. batch sampling (`seed=42`).
* **Slide 11**: Empirical DES verification chart (`figs_color/fig_des_poisson_match.png`) over $240{,}000$ post-warmup events at $\rho=0.8$: fraction of total time spent with $n$ customers ($\hat{P}_n = \Delta t_n / T$) matches $\text{Poisson}(0.8)$ within $\max_n |\hat{P}_n - P_n| = 0.00116$ ($\hat{P}_0 = 0.4493$, $\hat{L} = 0.8038$, balking $31.17\%$).
* **Slide 12**: Syntax-highlighted code block (`src/queue_simulator.py`).

### Slides 13–18: Classical Maximum Likelihood Estimation (7:45 – 11:15)
* **Slide 13 (Step 1)**: Sampling model $X_i \overset{\text{i.i.d.}}{\sim} \text{Poisson}(\rho)$, joint likelihood $L(\rho \mid x)$, log-likelihood $\ell(\rho)$, and score solution $\hat{\rho}_{\text{MLE}} = \bar{x}$.
* **Slide 14 (Step 2)**: Strict global concavity $\ell''(\rho) = -y/\rho^2 < 0$ for $y>0$, boundary supremum at $y=0$, and Fisher–Neyman factorization proving $\bar{x}$ is minimal complete sufficient for $\rho$.
* **Slide 15 (Step 3)**: Exact unbiasedness ($\mathbb{E}[\bar{x}] = \rho$), exact MSE $\rho/n$, Fisher information $I_n(\rho) = n/\rho$, Cramér–Rao Lower Bound ($\rho/n$), proving $\hat{\rho}_{\text{MLE}} = \bar{x}$ attains CRLB with equality (UMVUE).
* **Slide 16**: Syntax-highlighted MLE & 95% Wald CI code snippet.
* **Slides 17–18**: Color $\mathcal{O}(1/n)$ convergence plot (`fig1`) and significant **Paper Table 1** 15-cell contrast ($<5\%$ deviation across all cells, $0.00\%$ error at $n=200$, $86.0\%\text{--}89.5\%$ Wald coverage at $n=10$).

### Slides 19–25: Bayesian Inference & Empirical Calibration Audit (11:15 – 15:15)
* **Slides 19–20**: Summary of evaluating three priors (Conjugate Gamma, Objective Jeffreys, Inverted Beta) under two error/loss functions (SELF and PLF), posterior updating, and `estimators.py` code snippet (prior derivations in Annexures A.7–A.8).
* **Slides 21–22**: Color loss comparison plots (`fig2` SELF vs.\ PLF safety buffer; `fig10` all 3 prior families under both losses).
* **Slide 23 (Significant Bayesian Table & Paper Audit)**: Compact table at $n=10, \rho=0.5$ + honest audit of Paper Tables 2–5 and 7–8 (published Beta/InvBeta naming conflation and small-$n$ bias/CI mismatch vs.\ exact posterior shrinkage).
* **Slide 24 (Significant Table: Jeffreys Exact Replication)**: Paper Tables 6 & 9 contrast showing tight objective agreement across all sample sizes ($n=10 \dots 200$).
* **Slide 25**: Bayesian convergence visual (`fig12`) summarizing parameter sweeps across Tables 2–9 (95% interval coverage vs.\ over-conservatism moved to Annexure A.9).

### Slides 26–34: Machine Learning Pipeline, Results & Critical Scientific Audit (15:15 – 21:30)
* **Slides 26–27**: Color TikZ ML pipeline flowchart ($30{,}000$ sequences, stratified $70/15/15$ split, zero leakage) and ML architectures (`LinearRegression`, `DecisionTree`, `RandomForest`, `MLPRegressor`); feature extractor code & i.i.d.\ consistency critique moved to Annexure A.10.
* **Slides 28–29**: Color ML benchmark plot (`fig3`) and significant **Paper Table 11** contrast exposing internal contradictions (published Table 11 freezes MLE at `0.050`/`0.080` across both $n=10$ and $n=200$, violating $\rho/n = 0.0025$ verified in Table 1; NN `0.021` at $n=200$ is $\sim 8\times$ worse than true MLE; Table 10 vs.\ 11 and Sec.\ 7.1 vs.\ 7.2 clashes).
* **Slide 30 (Off-Grid Generalization Stress Test)**: Explains why on-grid RF (`0.55e-3`) sits below CRLB (`2.50e-3`) via discrete grid-prior shrinkage and shows unseen off-grid results ($\rho \in \{0.35, 0.65\}$, $1{,}000$ trials): at $n=200$, consistent MLE (`0.00185` / `0.00314`) beats RF (`0.01110` / `0.01083`) by **$3.5\text{--}6\times$**.
* **Slides 31–32**: Sample scaling plots (`fig4`, `fig9`) and **Paper Table 12** RF feature importance (`fig5`, `97.6%` weight on sufficient statistic $\bar{x}$).
* **Slide 33**: Computational Efficiency (**Paper Table 16**, `fig8`) contrasting realistic timings ($0.062\text{--}0.173\text{ ms}$ MLE vs.\ Paper's $0.4\text{--}0.6\text{ s}$) and including closed-form conjugate **Bayes Gamma** (`2.64 ms`).
* **Slide 34**: Stress Testing (**Paper Table 13**, `fig7`) auditing published anomalies, explaining `[0.2, 0.8]` saturation behind ML's "67.4\% cut", and showing **noise-corrected MLE** $\max(0, \bar{x} - \lambda_{\text{noise}})$ achieves **MSE $= 0.0102$** (theory $0.0100$) at $\lambda_{\text{noise}}=0.5$.

### Slides 35–40: Unified Synthesis, Decision Matrix, Conclusions & Q&A Summary (21:30 – 26:00)
* **Slide 35**: Unified synthesis separating verified replications (Tables 1, 6, 9) from theoretical divergence / internal contradictions (Tables 2–5, 7–8, 10–16).
* **Slide 36**: Operational Decision Matrix across Classical MLE, Bayes Gamma/Jeffreys, ML, and Noise-Corrected MLE.
* **Slide 37**: Project Conclusions & Future Extensions.
* **Slide 38**: Individual Contributions (joint equal work through Bayesian inference; Sachin: LR + DT; Nishchay: RF + NN).
* **Slide 39**: Academic References (`[1]`–`[8]`).
* **Slide 40**: Committee Q&A Quick-Reference Summary.

### Slides 41–50: Technical Annexures A.1–A.10 (Reference Proofs & Audits During Q&A)
* **Annexure A.1 (Slide 41)**: Stochastic Processes & Counting Processes (Ross, 2014).
* **Annexure A.2 (Slide 42)**: Axioms of a Homogeneous Poisson Process & Little-$o$ Setup.
* **Annexure A.3 (Slide 43)**: Deriving the Poisson PMF from Axioms — Boundary Case $n=0$.
* **Annexure A.4 (Slide 44)**: Deriving the Poisson PMF from Axioms — General Case $n \ge 1$.
* **Annexure A.5 (Slide 45)**: Exponential Inter-Arrival Times & Memorylessness Proof.
* **Annexure A.6 (Slide 46)**: Formal Definitions of Steady-State, Stationarity & Stability ($\rho < 1$ patient vs.\ $\rho < \infty$ balking).
* **Annexure A.7 (Slide 47)**: Conjugate Gamma & Objective Jeffreys Prior Formulations (SELF & PLF).
* **Annexure A.8 (Slide 48)**: Inverted Beta Prior (Tricomi $U$ / Quadrature) & Posterior Predictive PMFs.
* **Annexure A.9 (Slide 49)**: 95% Interval Coverage Audit — Under-Coverage vs.\ Over-Conservatism (`fig11`).
* **Annexure A.10 (Slide 50)**: Feature Extraction Code (`extract_features_from_sequence`) & i.i.d.\ Snapshot Consistency Critique.
