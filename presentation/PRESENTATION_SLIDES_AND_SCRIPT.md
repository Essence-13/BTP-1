# 30-Minute Defense Slide Deck & Verbatim Speaker Script (50 Slides)

**Project Title**: Traffic Intensity Estimation in Impatient $M/M/1$ Queues  
**Presentation Deck**: Monochrome 50-Slide LaTeX Beamer PDF (`presentation/presentation.pdf`, source `presentation/presentation.tex`)  

**Context**: B.Tech. Project Final Defense — Semester 7, Academic Year 2026-27  
**Target Duration**: 25–27 Minutes Presentation + 3–5 Minutes Committee Q&A (Total 30:00)  
**Team**: Sachin Kumar Sah (2023UMA0234), Nishchay Chaudhary (2023UMA0226)  
**Supervisor**: Dr. Nitin | **Department of Mathematics and Computing, Indian Institute of Technology, Jammu**  
**Core Paper**: Ammar, Das, & Al Harbi (*Applied Soft Computing*, 2025, ASOC 114495) | **Textbooks**: Ross (2014), Gross et al. (2008)

---

## Slide-by-Slide Content & Speaker Script (Slides 1–50)

### Slide 1: Title Slide (0:00 – 0:35)
* **Title**: Traffic Intensity Estimation in Impatient $M/M/1$ Queues
* **Script**:
  > *"Good afternoon, respected committee members and Dr. Nitin. We are Sachin Kumar Sah and Nishchay Chaudhary from the Department of Mathematics and Computing, IIT Jammu. Today we present our B.Tech. Project on estimating traffic intensity in single-server Markovian queues with customer balking, spanning stochastic derivations, discrete-event simulation, Classical MLE, Bayesian priors, and Machine Learning benchmarks."*

### Slide 2: Introduction: Reference Paper, Problem Statement & Example (0:35 – 1:15)
* **Section**: Introduction
* **Script**:
  > *"Our work builds on Ammar, Das, and Al Harbi (2025) in Applied Soft Computing. The central problem is estimating latent traffic intensity $\rho = \lambda / \mu$ when arriving customers observe the queue length $n$ and may balk with probability $n/(n+1)$—using only observable queue counts without knowing $\lambda$ or $\mu$. Take a hospital ER: patients walk out unrecorded when rooms are crowded, so raw intake logs severely understate true clinical arrival demand."*

### Slide 3: Key Contributions of the Paper & Project Objectives (1:15 – 1:50)
* **Section**: Introduction
* **Script**:
  > *"The reference paper makes five core contributions: a unified comparison of MLE, Bayesian, and ML estimators; robust multi-prior Bayesian inference under SELF and PLF; ML prediction from observable telemetry alone; noise and runtime stress analysis; and hybrid operational guidance. Our independent project proves the underlying theory from first principles, implements a full Python simulator and estimator suite, audits 95% confidence interval coverage, and validates all 16 paper tables."*

### Slide 4: Motivation & Real-World Applications of Customer Balking (1:50 – 2:25)
* **Section**: Introduction
* **Script**:
  > *"In classical patient $M/M/1$ queues, arrivals join unconditionally and mean occupancy $L = \rho/(1-\rho)$ explodes once $\rho \ge 1$. Across emergency rooms, call centers with wait announcements, cloud load balancers, and toll plazas, impatience introduces negative feedback via joining probability $b_n = 1/(n+1)$."*

### Slide 5: Sec 1.1: Literature Review Across Three Estimation Eras (2:25 – 3:05)
* **Section**: Sec 1: Theory
* **Script**:
  > *"Literature spans three eras. Classical inference began with Clarke (1957), Lilliefors (1966), and Haight's (1957) balking equilibrium models. Bayesian inference added flexible priors and Norstrom's (1996) precautionary loss via Dey (2008), Chowdhury and Mukherjee (2013), and Bura and Sharma (2023). Modern ML works by Du et al. (2016) and Baron et al. (2024) led directly to Ammar et al.'s (2025) unified framework."*

### Slide 6: Sec 1.2: Stochastic & Counting Processes (Ross, 2014) (3:05 – 3:40)
* **Section**: Sec 1: Theory
* **Script**:
  > *"Revising mathematical foundations from Ross (2014), we define a stochastic process $\{X(t), t \in [0,\infty)\}$ over discrete occupancy states $\{0,1,2,\dots\}$, and a counting process $\{N(t), t \ge 0\}$ tracking non-negative, integer-valued, non-decreasing arrival counts on $(s,t]$."*

### Slide 7: Sec 1.3: Poisson Process Axioms (Ross, 2014) (3:40 – 4:15)
* **Section**: Sec 1: Theory
* **Script**:
  > *"A counting process forms a homogeneous Poisson process at rate $\lambda > 0$ under five axioms: $N(0)=0$, independent increments, stationary increments, single-event rate $\lambda h + o(h)$, and negligible multiple arrivals $o(h)$. Partitioning $\{0,1,\ge 2\}$ yields zero-arrival probability $1 - \lambda h + o(h)$."*

### Slide 8: Sec 1.4: Deriving the Poisson PMF from Axioms (4:15 – 4:50)
* **Section**: Sec 1: Theory
* **Script**:
  > *"Defining $q_n(t) = P(N(t)=n)$ first, independent and stationary increments give the differential equations $q_0'(t) = -\lambda q_0(t)$ and $q_n'(t) + \lambda q_n(t) = \lambda q_{n-1}(t)$. Integrating from $q_0(t)=e^{-\lambda t}$ via $e^{\lambda t}$ yields by induction $P(N(t)=n) = \frac{(\lambda t)^n}{n!}e^{-\lambda t}$."*

### Slide 9: Sec 1.5: Exponential Inter-Arrivals & Memorylessness (4:50 – 5:25)
* **Section**: Sec 1: Theory
* **Script**:
  > *"Since waiting time $T_1 > t$ is equivalent to $N(t)=0$, inter-arrival gaps are i.i.d. $\text{Exp}(\lambda)$, and service completions are $\text{Exp}(\mu)$. Both obey memorylessness: future queue transitions depend solely on the present state."*

### Slide 10: Sec 2.1: Random Variables, Notation & Model Assumptions (5:25 – 6:05)
* **Section**: Sec 2: Model & Sim
* **Script**:
  > *"Moving to Section 2, we define our core random variable $X(t) \in \{0,1,2,\dots\}$ as total occupancy at time $t$, and only then define transient probabilities $p_n(t) = P(X(t)=n)$ and steady-state PMF $P_n$. Alongside arrival rate $\lambda$, service rate $\mu$, $\rho=\lambda/\mu$, and joining rule $b_n = 1/(n+1)$, we list all nine structural assumptions following Gross et al. (2008)."*

### Slide 11: Sec 2.2: Stationarity, Steady-State & System Stability (6:05 – 6:40)
* **Section**: Sec 2: Model & Sim
* **Script**:
  > *"Before balancing flows, we define three terms precisely: steady-state means $p_n(t) \to P_n$ independently of $X(0)$; stationarity means probabilities stop varying in time ($\frac{dp_n}{dt}=0$); and stability requires $P_0 > 0$, convergent sum $\sum P_n = 1$, and finite mean backlog $L < \infty$."*

### Slide 12: Sec 2.3: Transition Diagram & Forward Rate Equations (6:40 – 7:15)
* **Section**: Sec 2: Model & Sim
* **Script**:
  > *"Our state-transition diagram shows effective forward birth rates $\lambda_n = \frac{\lambda}{n+1}$ decreasing strictly with state $n$, while service death rate remains constant at $\mu$. Equating probability flow in minus flow out gives the forward differential-difference equations."*

### Slide 13: Sec 2.4: Deriving $\text{Poisson}(\rho)$: Cut & State-Wise Balance (7:15 – 8:00)
* **Section**: Sec 2: Model & Sim
* **Script**:
  > *"We derive equilibrium two ways. First, via recursive state-wise balance: fixing $n=0$ gives $\mu P_1 = \lambda P_0$; fixing $n=1$ and substituting cancels $\mu P_1$, giving $\mu P_2 = (\lambda/2)P_1$, continuing inductively for all $n$. Equivalently, stationary cut balance $\lambda_n P_n = \mu P_{n+1}$ gives $P_n = P_0 \frac{\rho^n}{n!}$. Normalizing yields $P_0 = e^{-\rho}$, proving $X \sim \text{Poisson}(\rho)$."*

### Slide 14: Sec 2.5: Unconditional Stability Proof & Physical Conclusion (8:00 – 8:35)
* **Section**: Sec 2: Model & Sim
* **Script**:
  > *"All three stability criteria hold for every finite $\rho \in (0,\infty)$: the exponential series converges everywhere with ratio $\lambda_n/\mu \to 0$, idle probability $P_0 = e^{-\rho} > 0$, and mean occupancy $L = \mathbb{E}[X] = \rho < \infty$. Physically, balking acts as a natural negative-feedback throttle."*

### Slide 15: Sec 2.6: Empirical DES Match vs. $\text{Poisson}(\rho=0.8)$ [COLOR PLOT] (8:35 – 9:15)
* **Section**: Sec 2: Model & Sim
* **Script**:
  > *"To validate the theory physically rather than assuming Poisson draws, this color plot runs our discrete-event queue simulator for 240,000 post-warmup events at $\lambda=0.8, \mu=1.0$. Continuous-time sojourn fractions (blue) match theoretical $\text{Poisson}(0.8)$ PMF values (orange/red) with empirical mean $0.8038$, $P_0 = 0.4493$, and max bin discrepancy $0.00116$."*

### Slide 16: Sec 2.7: DES Methodology & Statistical Sampling Bridge (9:15 – 9:50)
* **Section**: Sec 2: Model & Sim
* **Script**:
  > *"Our simulation architecture separates two roles: the continuous-time DES verifies physical queue behavior and balking rates ($31.17\%$ at $\rho=0.8$), while well-spaced steady-state epochs feed `sample_stationary_queue` to draw independent Poisson($\rho$) snapshots for 5,000-replication Monte Carlo studies."*

### Slide 17: Sec 2.8: Code Snippet: DES Simulator (`queue_simulator.py`) (9:50 – 10:25)
* **Section**: Sec 2: Model & Sim
* **Script**:
  > *"Here is our core next-event loop advancing the simulation clock between `next_arrival` and `next_departure`, testing $u < 1/(n+1)$ at arrivals, and rescheduling exponential clocks."*

### Slide 18: Sec 3.1: Classical MLE, Concavity & CRLB (10:25 – 11:00)
* **Section**: Sec 3: Classical MLE
* **Script**:
  > *"In Section 3, maximizing $\ell(\rho) = -n\rho + y\ln\rho - \sum\ln(x_i!)$ yields $\hat{\rho}_{\text{MLE}} = \bar{x}$. Since $\ell''(\rho) = -y/\rho^2 < 0$, the solution is strictly concave and attains the Cramér–Rao bound $\rho/n$. However, its Wald CI under-covers at $n=10$ and additive noise shifts $\bar{x}$ directly."*

### Slide 19: Sec 3.2: Code Snippet: Classical MLE & 95\% CI Audit (11:00 – 11:30)
* **Section**: Sec 3: Classical MLE
* **Script**:
  > *"These lines from `estimators.py` and `experiments.py` compute vectorized MLE point estimates, MSE, bias, and empirical coverage of asymptotic Wald intervals across 5,000 replications per $(\rho, n)$ cell."*

### Slide 20: Sec 3.3: Classical MLE $\mathcal{O}(1/n)$ Convergence Visualization (11:30 – 12:00)
* **Section**: Sec 3: Classical MLE
* **Script**:
  > *"Figure 1 confirms exact $\rho/n$ error decay from $n=10$ to $n=200$, with heavy congestion ($\rho=0.8$) exhibiting four times higher MSE than light load ($\rho=0.2$)."*

### Slide 21: Sec 3.4: Paper Table 1 vs. Sim: Classical MLE (15 Cells) (12:00 – 12:35)
* **Section**: Sec 3: Classical MLE
* **Script**:
  > *"Across all 15 cells of Ammar et al. Table 1, our Monte Carlo MSE tracks the published values within $5\%$, hitting $0.00\%$ discrepancy by $n=200$, while revealing small-sample Wald coverage gaps ($86.0\%\text{--}89.5\%$) omitted in the paper."*

### Slide 22: Sec 4.1: Bayesian Inference: Posterior Updating, SELF & PLF (12:35 – 13:10)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"Section 4 treats $\rho$ as random via Bayes' theorem. Under symmetric Squared Error Loss (SELF), the Bayes estimator is the posterior mean $\mathbb{E}[\rho|x]$; under Norstrom's Precautionary Loss (PLF), it is $\sqrt{\mathbb{E}[\rho^2|x]}$, enforcing a capacity safety buffer via Jensen's inequality."*

### Slide 23: Sec 4.2: Conjugate Gamma & Objective Jeffreys Priors (13:10 – 13:45)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"Conjugate $\text{Gamma}(a,b)$ updates analytically to $\text{Gamma}(a+y, b+n)$, giving closed-form SELF/PLF estimates and sub-millisecond CrIs. Objective Jeffreys prior $\rho^{-1/2}$ requires zero hyperparameters and yields $\text{Gamma}(y+0.5, n)$."*

### Slide 24: Sec 4.3: Inverted Beta Prior, Quadrature & Predictive PMF (13:45 – 14:20)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"Heavy-tailed Inverted Beta priors follow Tricomi $U$ expressions and yield strong small-$n$ variance reduction; centering the log-posterior kernel around $\rho_0$ stabilizes `scipy.integrate.quad`. We also list the exact posterior predictive PMFs across all three priors."*

### Slide 25: Sec 4.4: Code: Exact & Quadrature Bayes (`estimators.py`) (14:20 – 14:50)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"Our implementation evaluates Gamma and Jeffreys quantiles analytically and applies mode-centered numerical integration for Inverted Beta."*

### Slide 26: Sec 4.5: Bayesian Loss Comparison: SELF vs. PLF ($\rho=0.2$) (14:50 – 15:20)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"Comparing losses under $\text{Gamma}(1,1)$ at $\rho=0.2$: SELF achieves lower MSE ($0.0216$ vs. $0.0297$ at $n=10$), while PLF maintains a positive safety bias ($+0.1136$) tapering cleanly to $+0.0060$ by $n=200$."*

### Slide 27: Sec 4.6: Multi-Prior & Dual-Loss Contrast ($n=10$) (15:20 – 15:55)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"This multi-prior contrast explains why all three priors matter: Jeffreys delivers objective $\ge 93\%$ coverage, Gamma runs analytically in $0.29\text{ ms}$, and $\text{InvBeta}(2,2)$ achieves the lowest MSE ($0.0370$ vs. $0.0494$ MLE at $\rho=0.5$)."*

### Slide 28: Sec 4.7: Paper Tables 2 & 3 vs. Sim: Prior Sensitivity (15:55 – 16:30)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"Contrasting Paper Tables 2 and 3 at $n=10$: all Bayesian 95\% credible intervals remain strictly above zero, whereas MLE's Wald lower bound turns negative ($-0.049$) at $\rho=0.2$."*

### Slides 29–33: Sec 4.8–4.12: Complete Contrasts of Paper Tables 4–9 (16:30 – 18:10)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"Slides 29 to 33 verify Paper Tables 4 through 9 across Inverted Beta, Gamma, and Jeffreys priors under both SELF and PLF with 95\% credible intervals and coverage probabilities. Notably, Jeffreys replicates Tables 6 and 9 to three significant digits ($0.2493$ vs. $0.2495$ SELF; $0.2937$ vs. $0.2939$ PLF at $n=10$), and all configurations converge to $\text{MSE}=0.0010$ by $n=200$."*

### Slide 34: Sec 4.13: Bayesian Prior & Sample Scaling Synthesis (18:10 – 18:40)
* **Section**: Sec 4: Bayesian
* **Script**:
  > *"Figure 12 visually confirms consistent bias--variance shrinkage at small $n$ and uniform $\mathcal{O}(1/n)$ convergence across all Bayesian specifications."*

### Slide 35: Sec 5.1: End-to-End Simulation & ML Pipeline Flowchart (18:40 – 19:20)
* **Section**: Sec 5: ML Setup
* **Script**:
  > *"Section 5 sets up the ML pipeline: generating $30{,}000$ sequences across $(\rho, n)$, extracting 10 observable sequence features, performing a stratified $70/15/15$ train-validation-test split with training-only standardization, fitting four regressors, and benchmarking against bootstrap 95\% CIs and stress perturbations."*

### Slide 36: Sec 5.2: Data & 10-Feature Code (`queue_simulator.py`) (19:20 – 19:55)
* **Section**: Sec 5: ML Setup
* **Script**:
  > *"Our feature extractor computes 10 statistics from raw queue counts alone—sample mean, variance, skewness proxy, idle probability $\hat{P}_0$, heavy-congestion fraction $\hat{P}_{\ge 2}$, peak length, state-difference variance, lag-1 autocorrelation, and split-half rolling means."*

### Slide 37: Sec 5.3: ML Configurations & Training (`estimators.py`) (19:55 – 20:30)
* **Section**: Sec 5: ML Setup
* **Script**:
  > *"We configure Linear Regression, depth-5 Decision Tree, 100-tree Random Forest, and a $64\text{-}32\text{-}16$ ReLU MLP with L2 penalty $\alpha=0.01$."*

### Slides 38–42: Sec 6.1–6.5: ML Results & Paper Tables 10, 11, 12, 14, 16 (20:30 – 23:05)
* **Section**: Sec 6: ML Results
* **Script**:
  > *"In Section 6, ML regressors beat MLE and Bayesian SELF across every regime: cutting $n=10$ error roughly in half at $\rho=0.5$ and over $3\times$ at $\rho=0.8$, reaching $0.53\text{--}0.55 \times 10^{-3}$ MSE by $n=200$. Non-overlapping bootstrap 95\% CIs verify Tables 10, 11, and 14. Feature importance highlights $\bar{x}$ ($97.6\%$) aided by higher-order signals ($2.4\%$, Table 12), while vectorized inference executes in $0.008\text{--}0.54\text{ ms}$ versus $1.91\text{ s}$ for quadrature (Table 16)."*

### Slides 43–44: Sec 7.1–7.2: Stress Testing & Paper Tables 13 & 15 (23:05 – 24:15)
* **Section**: Sec 7: Synthesis
* **Script**:
  > *"In Section 7, Poisson measurement noise ($\lambda_{\text{noise}}=0.5$) triggers an analytical $+5{,}070\%$ MSE explosion in Classical MLE ($0.0050 \to 0.2570$) because raw bias squared contributes $0.250$. Neural Nets ($0.0839$) and Random Forests ($0.0859$) slash this error by $67.4\%$, and match Tables 13 and 15 under both noise and balking shifts."*

### Slides 45–46: Sec 7.3–7.4: Three-Paradigm Synthesis & 95\% CI Audit (24:15 – 25:25)
* **Section**: Sec 7: Synthesis
* **Script**:
  > *"Synthesizing all three paradigms with confidence intervals: MLE under-covers at $n=10$ ($86\text{--}89.5\%$), Bayesian credible intervals preserve $\ge 93.1\%$ coverage with controllable PLF safety bias, and ML leads point accuracy and noise resilience."*

### Slides 47–49: Decision Matrix, Conclusions, Future Work & References (25:25 – 26:45)
* **Section**: Conclusion / References
* **Script**:
  > *"Our operational decision matrix gives a clear rule: use MLE on pristine edge telemetry, Bayesian PLF where under-provisioning is dangerous, and Random Forests or Neural Networks for noisy real-world streams. Future work extends these estimators to customer reneging ($M/M/1+M$), multi-server queues, non-Markovian traces, and hybrid Bayesian Neural Networks."*

### Slide 50: Committee Q&A Quick-Reference Summary (26:45 – 30:00)
* **Section**: Q&A
* **Script**:
  > *"Thank you for your attention. We welcome questions from the committee."*
