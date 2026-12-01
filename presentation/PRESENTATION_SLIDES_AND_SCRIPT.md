# B.Tech. Project -- 1 Presentation Deck & Speaker Script (51 Slides: 45 Main + 6 Annexures)

**Project Title**: Benchmarking Parametric, Bayesian, and Machine Learning Estimators for Congestion Analysis in Impatient Queueing Systems  
**Presentation Deck**: 51-Slide Single-Column Academic Beamer PDF (`presentation/presentation.pdf`, source `presentation/presentation.tex`, `Boadilla` + `seahorse` theme with pure-black typography)  

**Context**: B.Tech. Project -- 1 — Semester 7, Academic Year 2026–27  
**Target Duration**: 25–27 Minutes Presentation (Slides 1–45) + 3–5 Minutes Committee Q&A (supported by Annexures A.1–A.6 on Slides 46–51)  
**Team**: Sachin Kumar Sah (2023UMA0234), Nishchay Chaudhary (2023UMA0226)  
**Supervisor**: Dr. Nitin | **Department of Mathematics, Indian Institute of Technology, Jammu**  
**Core Benchmark Study**: Ammar, Das, & Al Harbi (*Applied Soft Computing*, 2025, ASOC 114495) | **Textbooks**: Ross (2014), Gross et al. (2008)

---

## Slide-by-Slide Summary & Speaker Script (Slides 1–51)

### Slide 1: Title Slide (0:00 – 0:30)
> *"Good afternoon, respected committee members and Dr. Nitin. We are Sachin Kumar Sah and Nishchay Chaudhary from the Department of Mathematics, Indian Institute of Technology, Jammu. Today we present our B.Tech. Project -- 1 on benchmarking parametric, Bayesian, and machine learning estimators for congestion analysis in impatient queueing systems."*

### Slides 2–4: Introduction, Core Contributions & Real-World Motivation (0:30 – 2:15)
* **Slide 2**: Problem Statement & Real-World ER Triage Example ($\rho = \lambda/\mu$, joining probability $b_n = \frac{1}{n+1}$, estimating latent $\rho$ strictly from observable counts $\{x_1, \dots, x_n\}$).
* **Slide 3**: Core Study Contributions (Ammar et al., 2025): comparative evaluation across classical, Bayesian, and ML methods; ML accuracy/robustness claims; Bayesian SELF robustness; practical applicability.
* **Slide 4**: Motivation & Real-World Applications (preventing $\frac{\rho}{1-\rho}$ blow-up in ERs, call centers, toll plazas, and cloud gateways).
> *"In an emergency room facing 8 potential patients per hour and treating 10, crowded-room balking leaves arrivals unrecorded, hiding true clinical pressure. Because standard patient $M/M/1$ queues blow up as $\rho \to 1$, understanding and benchmarking estimators under $b_n = \frac{1}{n+1}$ is vital."*

### Slides 5–10: Queue Model Formulation, State-Wise Balance & Stability (2:15 – 6:15)
* **Slides 5–7**: Three-step queue formulation defining primitives $\{N(t), t\ge 0\}$, $S_k$, $X(t)$, $p_n(t)$, $P_n$, balking rule $b_n = \frac{1}{n+1}$, effective arrival rates $\lambda_n = \frac{\lambda}{n+1}$, and structural Markovian assumptions (with foundational stochastic-process & Poisson proofs cleanly placed in Annexures A.1–A.6).
* **Slide 8**: Color TikZ state-transition diagram and forward Kolmogorov probability-rate equations via $(t, t+h]$ balance.
* **Slide 9**: Equilibrium proof ($X \sim \text{Poisson}(\rho)$) derived using state-wise flow balance ("fix state $n$, equate Flow In = Flow Out" inductively + $\sum P_n = 1$).
* **Slide 10**: Theorem proving unconditional stability for every $\rho \in (0, \infty)$ + physical interpretation of negative feedback.
> *"Defining every variable before use, we formulate the balking queue in three explicit steps, draw the state-transition rates, and apply state-wise flow balance iteratively at each state $n$ to prove $X \sim \text{Poisson}(\rho)$ and unconditional stability for all finite $\rho$."*

### Slides 11–13: Discrete-Event Simulation (DES) Validation & Sampling Bridge (6:15 – 8:00)
* **Slide 11**: Explains **why** DES is needed and what it achieves: it simulates physical continuous-time arrival/balking/departure mechanics *without* hardcoding any Poisson formula, independently confirming convergence to $\text{Poisson}(\rho)$, and bridges correlated physical traces to widely spaced i.i.d. snapshots (`sample_stationary_queue`) — while flagging the conceptual caveat that lag-1 correlation and diff-variance vanish on i.i.d. snapshots.
* **Slide 12**: Empirical DES verification chart (`figs_color/fig_des_poisson_match.png`) over $240{,}000$ post-warmup events at $\rho=0.8$ ($\hat{P}_0 = 0.4493$ vs.\ $0.4493$, $\hat{L} = 0.8038$, balking $31.17\%$, max PMF error $0.00116$).
* **Slide 13**: Syntax-highlighted code block (`src/queue_simulator.py`).
> *"Our discrete-event simulator serves an essential epistemological purpose: rather than assuming Poisson samples blindly, Slides 11–12 prove that physical exponential arrivals, $1/(X+1)$ balking, and exponential service converge empirically to Poisson$(0.8)$ within 0.00116 across all states."*

### Slides 14–19: Classical Maximum Likelihood Estimation (8:00 – 11:30)
* **Slide 14 (Step 1)**: Sampling model $X_i \overset{\text{i.i.d.}}{\sim} \text{Poisson}(\rho)$, joint likelihood $L(\rho \mid x)$, log-likelihood $\ell(\rho)$, and score solution $\hat{\rho}_{\text{MLE}} = \bar{x}$.
* **Slide 15 (Step 2)**: Strict global concavity $\ell''(\rho) = -y/\rho^2 < 0$ for $y>0$, boundary supremum at $y=0$, and Fisher–Neyman factorization proving $\bar{x}$ is minimal complete sufficient for $\rho$.
* **Slide 16 (Step 3)**: Exact unbiasedness ($\mathbb{E}[\bar{x}] = \rho$), variance $\rho/n$, exact Fisher information $I_n(\rho) = n/\rho$, Cramér–Rao Lower Bound ($\rho/n$), plus critical scope caveat: **CRLB binds unbiased estimators only** (biased shrinkage can drop MSE below $\rho/n$), and Wald CIs under-cover at small $n$ (even turning negative: $-0.049$ at $\rho=0.2$).
* **Slide 17**: Syntax-highlighted MLE & 95% Wald CI code snippet.
* **Slides 18–19**: Color $\mathcal{O}(1/n)$ convergence plot (`fig1`) and significant **Paper Table 1** 15-cell contrast (all simulated MSEs match theory $\rho/n$ and published Table 1 within $<5\%$, hitting $0.00\%$ error at $n=200$, with $86.0\%\text{--}89.5\%$ coverage at $n=10$).

### Slides 20–29: Bayesian Inference & Empirical Calibration Audit (11:30 – 16:30)
* **Slides 20–23**: Posterior updating, SELF vs.\ Norstrom's Precautionary Loss Function (PLF), conjugate Gamma$(a,b)$, objective Jeffreys prior ($\rho^{-1/2}$), non-conjugate Inverted Beta prior with Tricomi $U$ normalization, mode-centered adaptive quadrature stability fix, posterior predictive distributions, and `estimators.py` code snippet.
* **Slides 24–25**: Color loss comparison plots (`fig2` SELF vs.\ PLF safety buffer; `fig10` all 3 prior families under both losses).
* **Slide 26 (Significant Bayesian Table & Paper Audit)**: Compact table at $n=10, \rho=0.5$ across priors + honest audit of Paper Tables 2–5 and 7–8 (published Beta/InvBeta naming conflation and small-$n$ bias/CI mismatch vs.\ exact posterior shrinkage).
* **Slide 27 (Significant Table: Jeffreys Exact Replication)**: Paper Tables 6 & 9 contrast showing tight objective agreement across all sample sizes ($n=10 \dots 200$).
* **Slides 28–29**: Bayesian convergence visual (`fig12`) and 95% interval coverage audit (`fig11`), clarifying the coverage nuance: $\text{InvBeta}(1,1)$ reaching $100.0\%$ coverage at $\rho=0.2, n=10$ is **over-conservative / over-wide** ($0.5451$ vs.\ $0.4962$), whereas MLE's $86.0\%\text{--}89.5\%$ is genuine under-coverage.

### Slides 30–39: Machine Learning Pipeline, Results & Critical Scientific Audit (16:30 – 22:30)
* **Slides 30–32**: Color TikZ ML pipeline flowchart ($30{,}000$ sequences, stratified $70/15/15$ split, zero leakage); feature extractor code with explicit methodological critique highlighting that sequential features (`lag1_corr`, `diff_var`, rolling halves) carry zero information on i.i.d. snapshots; ML architectures (LR, DT, RF, MLP).
* **Slides 33–34**: Color ML benchmark plot (`fig3`) and significant **Paper Table 11** contrast exposing internal contradictions in Ammar et al. (2025): published Table 11 keeps MLE flat at $0.050$ ($0.080$) for both $n=10$ and $n=200$, directly violating consistency ($\rho/n = 0.0025$) verified in Paper Table 1; published NN at $n=200$ ($0.021$) is $8\times$ worse than true MLE; Table 10 conflicts with Table 11 and Section 7.1 clashes with 7.2.
* **Slide 35 (Off-Grid Generalization Stress Test)**: Explains why RF reaches $0.55\times 10^{-3}$ on-grid vs.\ CRLB $2.50\times 10^{-3}$ (discrete grid $\rho \in \{0.2, 0.5, 0.8\}$ embeds a strong prior) and presents direct off-grid measurements at unseen $\rho \in \{0.35, 0.65\}$ ($1{,}000$ trials): at $n=200$, consistent MLE ($0.00185$ / $0.00314$) beats Random Forest ($0.01110$ / $0.01083$) by **$3.5\text{--}6\times$**.
* **Slides 36–37**: Sample scaling plots (`fig4`, `fig9`) and **Paper Table 12** RF feature importance (`fig5`, $97.6\%$ weight on $\bar{x}$), connecting directly back to Fisher–Neyman sufficiency.
* **Slide 38**: Computational Efficiency (**Paper Table 16**, `fig8`) contrasting realistic vectorized timings ($0.062\text{--}0.173\text{ ms}$ MLE vs.\ Paper's implausible $0.4\text{--}0.6\text{ s}$) and adding closed-form conjugate **Bayes Gamma** ($2.64\text{ ms}$, $>2\times$ faster than RF).
* **Slide 39**: Stress Testing (**Paper Table 13**, `fig7`) auditing the paper's suspiciously smooth rows and Bayes noise discrepancy, explaining the $[0.2, 0.8]$ output saturation artifact behind ML's "67.4\% noise cut", and demonstrating the fair **noise-corrected baseline** $\max(0, \bar{x} - \lambda_{\text{noise}})$ achieving **MSE $= 0.0102$** (theory $0.0100$) at $\lambda_{\text{noise}}=0.5$.

### Slides 40–45: Unified Synthesis, Decision Matrix, Conclusions & Q&A Summary (22:30 – 26:30)
* **Slide 40**: Unified synthesis separating verified replications (Tables 1, 6, 9) from theoretical divergence / internal contradictions (Tables 2–5, 7–8, 10–16).
* **Slide 41**: Operational Decision Matrix across Classical MLE, Bayes Gamma/Jeffreys, ML, and Noise-Corrected MLE.
* **Slide 42**: Project Conclusions & Future Extensions (continuous-prior DES trajectory training, reneging $M/M/1+M$, multi-server $M/M/c$, $M/G/1$, noise-aware Bayesian likelihoods).
* **Slide 43**: Individual Contributions (joint equal work through Bayesian inference; Sachin: LR + DT; Nishchay: RF + NN).
* **Slide 44**: Academic References (`[1]`–`[8]`).
* **Slide 45**: Committee Q&A Quick-Reference Summary.

### Slides 46–51: Technical Annexures A.1–A.6 (Reference Proofs During Q&A)
* **Annexure A.1 (Slide 46)**: Stochastic Processes & Counting Processes (Ross, 2014).
* **Annexure A.2 (Slide 47)**: Axioms of a Homogeneous Poisson Process & Little-$o$ Setup.
* **Annexure A.3 (Slide 48)**: Deriving the Poisson PMF from Axioms — Boundary Case $n=0$.
* **Annexure A.4 (Slide 49)**: Deriving the Poisson PMF from Axioms — General Case $n \ge 1$.
* **Annexure A.5 (Slide 50)**: Exponential Inter-Arrival Times & Memorylessness Proof.
* **Annexure A.6 (Slide 51)**: Formal Definitions of Steady-State, Stationarity & Stability ($\rho < 1$ patient vs.\ $\rho < \infty$ balking).
