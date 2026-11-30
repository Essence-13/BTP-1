# 30-Minute Defense Slide Deck & Verbatim Speaker Script (55 Slides)

**Project Title**: Traffic Intensity Estimation in Impatient $M/M/1$ Queues  
**Presentation Deck**: 55-Slide Single-Column Academic Beamer PDF (`presentation/presentation.pdf`, source `presentation/presentation.tex`)  

**Context**: B.Tech. Project Final Defense — Semester 7, Academic Year 2026-27  
**Target Duration**: 25–27 Minutes Presentation + 3–5 Minutes Committee Q&A (Total 30:00)  
**Team**: Sachin Kumar Sah (2023UMA0234), Nishchay Chaudhary (2023UMA0226)  
**Supervisor**: Dr. Nitin | **Department of Mathematics and Computing, Indian Institute of Technology, Jammu**  
**Core Paper**: Ammar, Das, & Al Harbi (*Applied Soft Computing*, 2025, ASOC 114495) | **Textbooks**: Ross (2014), Gross et al. (2008)

---

## Slide-by-Slide Summary & Speaker Script (Slides 1–55)

### Slide 1: Title Slide (0:00 – 0:30)
> *"Good afternoon, respected committee members and Dr. Nitin. We are Sachin Kumar Sah and Nishchay Chaudhary from the Department of Mathematics and Computing, IIT Jammu. Today we present our B.Tech. Project on estimating traffic intensity in $M/M/1$ queues with customer balking using Classical MLE, Bayesian priors, and Machine Learning."*

### Slide 2: Introduction: Reference Paper, Problem Statement & Example (0:30 – 1:10)
> *"Our study builds on Ammar, Das, and Al Harbi (2025) in Applied Soft Computing. The central challenge is estimating latent traffic intensity $\rho = \lambda/\mu$ from observable queue counts alone—without knowing $\lambda$ or $\mu$—when arriving customers balk with probability $\frac{n}{n+1}$. In a hospital emergency room, for instance, patients seeing crowded waiting rooms leave unrecorded, hiding true clinical demand unless balking is modeled properly."*

### Slide 3: Key Contributions of the Reference Paper (1:10 – 1:45)
> *"The core paper contributes four advances: first, a comprehensive comparative analysis of Classical MLE, Bayesian inference, and Machine Learning under balking; second, demonstrating the effectiveness and real-time speed of Machine Learning models—especially neural networks and random forests—under noisy and high-variability conditions; third, establishing the robustness of Bayesian estimation under SELF and the Inverted Beta prior; and fourth, delivering practical applicability insights and a pathway toward hybrid Bayesian–ML approaches."*

### Slide 4: Motivation & Real-World Applications of Customer Balking (1:45 – 2:20)
> *"In standard patient $M/M/1$ queues, expected occupancy $\frac{\rho}{1-\rho}$ explodes at $\rho \ge 1$. Across emergency rooms, call centers, cloud gateways, and toll plazas, impatience stabilizes queues naturally via joining probability $b_n = \frac{1}{n+1}$, while leaving true arrival pressure latent."*

### Slides 5–9: Mathematical Theory Revision (2:20 – 5:10)
* **Slide 5**: Stochastic processes $\{X(t), t \in [0,\infty)\}$ and counting processes $\{N(t), t \ge 0\}$ (Ross, 2014).
* **Slide 6**: Axioms of a homogeneous Poisson process + zero-arrival probability $1 - \lambda h + o(h)$.
* **Slide 7–8**: Differential derivation of Poisson PMF ($n=0$ boundary and inductive general $n \ge 1$ proof).
* **Slide 9**: Inter-arrival $\text{Exp}(\lambda)$ derivation via $\{T_1 > t\} \iff \{N(t)=0\}$, exponential service, and memorylessness enabling Markovian transitions.
> *"Revising core foundations from Ross (2014), we define stochastic and counting processes, state the Poisson axioms, derive $P(N(t)=n) = \frac{(\lambda t)^n}{n!}e^{-\lambda t}$ by induction, and prove memorylessness of exponential inter-arrival and service gaps."*

### Slides 10–18: Queue Modeling, Equilibrium Proof & Simulation (5:10 – 9:55)
* **Slide 10–11**: Define $X(t)$, $p_n(t)=P(X(t)=n)$, $P_n$, $\lambda$, $\mu$, $\rho$, $b_n=\frac{1}{n+1}$, $\lambda_n=\frac{\lambda}{n+1}$ before stating the structural assumptions of the balking queue (Gross et al., 2008).
* **Slide 12**: Clear definitions of steady-state, stationarity, and stability ($\rho < 1$ patient vs.\ $\rho < \infty$ balking).
* **Slide 13–14**: Color TikZ transition diagram, forward equations, recursive state-wise balance (fixing state $n$), stationary cut balance, and exact $X \sim \text{Poisson}(\rho)$ proof.
* **Slide 15**: Three stability criteria verified for all $\rho < \infty$ + physical conclusion on negative feedback.
* **Slide 16**: **Color empirical DES verification plot** (`figs_color/fig_des_poisson_match.png`) from 240,000 post-warmup events at $\rho=0.8$ ($\hat{P}_0 = 0.4493$, $\hat{L}=0.8038$, balking $31.17\%$, max error $0.00116$).
* **Slides 17–18**: Continuous-time DES methodology, i.i.d.\ stationary snapshot bridge, and syntax-highlighted `queue_simulator.py` code block.
> *"Defining every variable before use, we establish stationarity and stability, derive $X \sim \text{Poisson}(\rho)$ using both state-wise and cut balance, prove unconditional stability for all $\rho < \infty$, verify it physically via a 240,000-event discrete-event simulation in color, and walk through our simulator code."*

### Slides 19–22: Classical Maximum Likelihood Estimation (9:55 – 12:15)
* **Slide 19–20**: MLE likelihood, $\ell'(\rho)=0 \implies \hat{\rho}=\bar{x}$, strict concavity $\ell''(\rho)<0$, CRLB $\rho/n$, Wald CI weaknesses, and syntax-highlighted MLE/CI code block.
* **Slide 21–22**: Color MSE convergence curve (`fig1`) and full 15-cell Paper Table 1 vs.\ Simulation comparison ($<5\%$ error across all cells, $0.00\%$ by $n=200$, plus $86.0\%\text{--}89.5\%$ Wald coverage at $n=10$).

### Slides 23–35: Bayesian Inference (12:15 – 18:10)
* **Slides 23–25**: Bayes' theorem, SELF ($\mathbb{E}[\rho|x]$) vs.\ Norstrom's PLF ($\sqrt{\mathbb{E}[\rho^2|x]}$), conjugate Gamma, objective Jeffreys, Inverted Beta Tricomi $U$ formulas, mode-centered quadrature fix, and posterior predictive PMFs (Paper Eqs.\ 18–20).
* **Slide 26**: Syntax-highlighted code block (`estimators.py`).
* **Slides 27–28**: Color comparison plots (`fig2` SELF vs.\ PLF; `fig10` across all 3 priors & 2 losses).
* **Slides 29–35**: Full contrasts with 95% CIs & coverage probabilities for **Paper Tables 2, 3, 4, 5, 6, 7, 8, and 9** alongside `fig12` visual synthesis.

### Slides 36–38: Machine Learning Pipeline Setup (18:10 – 20:05)
* **Slide 36**: Color TikZ workflow diagram ($30{,}000$ sequences, 10 observable features, stratified $70/15/15$ split, \texttt{StandardScaler} on train only).
* **Slides 37–38**: Syntax-highlighted code blocks for `extract_features_from_sequence` and `get_ml_models` (LR, DT, RF, MLP).

### Slides 39–46: Machine Learning Results & Paper Comparison (20:05 – 23:30)
* **Slides 39–42**: Color benchmark (`fig3`), Paper Table 10 pooled MSE with bootstrap 95% CIs, Paper Tables 11 & 14 across $n=10, 200$, and Paper-vs-Simulation alignment (`fig9`).
* **Slides 43–46**: ML sample scaling (`fig4`), RF feature importance vs.\ Paper Table 12 (`fig5`), predictive occupancy validation (`fig6`), and execution runtime contrast matching Paper Table 16 (`fig8`: $0.39\text{--}5.53\text{ ms}$ per $1{,}000$-batch ML vs.\ $1.74\text{ s}$ quadrature).

### Slides 47–51: Stress Testing & Three-Paradigm Synthesis (23:30 – 26:15)
* **Slides 47–49**: Color robustness plot (`fig7`), exact analytical proof of the $+5{,}070\%$ MLE noise surge ($0.0050 \to 0.2570$ vs.\ $0.0839$ Neural Net, $-67.4\%$), Paper Tables 13 & 15 vs.\ Simulation, and `fig13` stress comparison.
* **Slides 50–51**: 95% CI coverage & bias synthesis (`fig11`) and unified quantitative three-paradigm table across $\rho \in \{0.2, 0.5, 0.8\}$ with CIs.

### Slides 52–55: Conclusion, Decision Matrix, Future Work, References & Q&A (26:15 – 30:00)
* **Slide 52**: Operational Decision Matrix balancing MSE accuracy, prior interpretability, uncertainty CIs, risk asymmetry, noise immunity, and batch latency.
* **Slide 53**: Project Conclusions & Future Extensions ($M/M/1+M$ reneging, $M/M/c$ multi-server, non-Markovian traces, online $\lambda(t)$, and hybrid BNNs).
* **Slide 54**: Individual Contributions (equal & independent joint contributions through Bayesian inference; Sachin: LR + DT; Nishchay: RF + NN).
* **Slide 55**: References (`[1]`–`[8]`).
* **Slide 56**: Anticipated Defense Q&A summary and closing.
