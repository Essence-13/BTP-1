# 30-Minute Presentation Slide Deck & Speaker Script

**Project Title**: Benchmarking Parametric, Bayesian, and Data-Driven Estimators for Congestion Analysis in Impatient Queueing Systems  
**Context**: B.Tech. Project Final Defense — Semester 7, Academic Year 2026-27 (3 Credits)  
**Target Duration**: 22–24 Minutes Presentation + 6–8 Minutes Committee Q&A  
**Team**: Sachin Kumar Sah (2023UMA0234), Nishchay Chaudhary (2023UMA0226)  
**Supervisor**: Dr. Nitin | **Department**: **Department of Mathematics and Computing**, **Indian Institute of Technology, Jammu**  

---

## Slide-by-Slide Outline & Exact Speaker Talking Points

---

### Slide 1: Title & Overview
* **Visual**:
  * Title: *Benchmarking Parametric, Bayesian, and Data-Driven Estimators for Congestion Analysis in Impatient Queueing Systems*
  * Subtitle: A Comparative Study of Classical MLE, Bayesian Priors, and Machine Learning under Customer Balking
  * Project: B.Tech. Project — Semester 7, Academic Year 2026-27 (November 2026)
  * Presenters: Sachin Kumar Sah (2023UMA0234), Nishchay Chaudhary (2023UMA0226)
  * Supervisor: Dr. Nitin
  * **Department of Mathematics and Computing**, **Indian Institute of Technology, Jammu**
* **Time**: 0:00 – 1:00 (1 min)
* **Speaker Script**:
  > *"Good afternoon, Professor and respected committee members. Welcome to our final Bachelor's Project presentation.  
  > In service systems—from cloud microservices and network routers to hospital emergency rooms and contact centers—understanding congestion is crucial for capacity planning. The critical parameter governing this congestion is the traffic intensity, $\rho$.  
  > However, in the real world, customers are impatient: they look at long queues and balk—they leave without entering. When this happens, classical queueing formulas break down.  
  > Over the course of this semester, we have mathematically modeled, implemented, and benchmarked three distinct paradigms to estimate traffic intensity under balking: Classical Maximum Likelihood, Bayesian Inference under multiple loss functions, and Supervised Machine Learning. Today, we will present our theoretical derivations, empirical findings, and operational guidelines."*

---

### Slide 2: Motivation & The Real-World Phenomenon of Balking
* **Visual**:
  * Diagram of a Queue: Arrivals $\to$ Visual Check of Queue Length $n$ $\to$ Branch [Join with prob $b_n$ / Balk with prob $1 - b_n$].
  * Real-world callout boxes:
    1. **Healthcare Triage**: Walkouts due to ER wait times conceal patient illness severity.
    2. **Cloud/Datacenters**: Ingress gateway dropping incoming TCP syn packets when buffer exceeds limits.
    3. **Telecommunication Call Centers**: Customers hanging up after hearing high estimated waiting times.
* **Time**: 1:00 – 2:30 (1.5 min)
* **Speaker Script**:
  > *"Let us begin with the core operational motivation. Traditional queueing models, such as the classical $M/M/1$, assume customers arrive according to a Poisson process and wait patiently forever. Under that assumption, the system explodes whenever arrival rate $\lambda$ approaches or exceeds service rate $\mu$.  
  > But human and automated agents exhibit balking. If an arrival sees a long queue, they assess the delay and refuse to enter.  
  > If system administrators ignore this balking behavior and apply standard formulas, they will severely underestimate latent demand. They will conclude the system is underutilized when, in fact, dozens of customers are turning away at the door. Accurately estimating the true underlying arrival rate and traffic intensity $\rho = \lambda/\mu$ from noisy, discrete observations is an open and vital problem."*

---

### Slide 3: Problem Statement & Project Objectives
* **Visual**:
  * Three Pillars Diagram:
    * **Pillar 1: Theory**: Characterize the steady-state distribution of $M/M/1$ with balking.
    * **Pillar 2: Multi-Paradigm Formulations**: Derive Classical MLE, Bayesian estimators (Gamma, Jeffreys, Inverted Beta under SELF and PLF), and train ML regressors on observable features.
    * **Pillar 3: Empirical Benchmarking**: Measure MSE, bias, variance, 95% interval coverage, noise robustness, and execution runtime via $5,000$ Monte Carlo replications (plus ML sequence training/test evaluation and stress testing).
* **Time**: 2:30 – 3:30 (1 min)
* **Speaker Script**:
  > *"Our project addresses three primary research objectives:  
  > First, to analytically investigate the Markovian birth-death process under state-dependent joining probability $b_n = \frac{1}{n+1}$, proving its invariant measure and unconditional stability.  
  > Second, to formulate three competing families of estimators: classical MLE, Bayesian estimation across symmetric and asymmetric loss functions, and non-parametric machine learning models.  
  > Third, to conduct a comprehensive empirical evaluation of these methods across varying traffic intensities and sample sizes, stress-testing them under stochastic measurement noise and examining their computational efficiency."*

---

### Slide 3B: Theoretical Prerequisites: The Poisson Process
* **Visual**:
  * **Counting Process Definition**: $\{N(t), t \ge 0\}$ counts total potential arrivals in $[0, t]$, non-decreasing with $N(0)=0$.
  * **Five Foundational Axioms**:
    1. $N(0) = 0$.
    2. Independent increments across disjoint intervals.
    3. Stationary increments depending only on duration $h$.
    4. Orderliness: $P(1 \text{ arrival in } h) = \lambda h + o(h)$.
    5. Absence of simultaneous arrivals: $P(\ge 2 \text{ in } h) = o(h)$.
    $\implies$ Zero arrivals in window $h$: $P(0 \text{ in } h) = 1 - \lambda h + o(h)$.
  * **Differential-Difference Derivation**:
    * $n=0$: $\frac{d P_0(t)}{dt} = -\lambda P_0(t) \implies P_0(t) = e^{-\lambda t}$
    * $n \ge 1$: $\frac{d P_n(t)}{dt} + \lambda P_n(t) = \lambda P_{n-1}(t) \implies P_n(t) = \frac{(\lambda t)^n}{n!} e^{-\lambda t}$
    * Setting $t=1$: $A = N(1) \sim \text{Poisson}(\lambda)$.
  * **Inter-Arrival & Markovian Property**:
    * $P(T_1 > t) = P(N(t)=0) = e^{-\lambda t} \implies T_i \stackrel{\text{i.i.d.}}{\sim} \text{Exp}(\lambda)$; memoryless property ($P(T>s+t \mid T>s)=P(T>t)$) makes queue occupancy $\{X(t), t \ge 0\}$ a CTMC ($M/M/1/\infty/\infty/\text{FCFS}$).
* **Time**: 3:30 – 4:45 (1.25 min)
* **Speaker Script**:
  > *"Before modeling customer impatience, let us briefly review the stochastic theoretical prerequisites.  
  > We define potential arrivals via a continuous-time counting process $N(t)$. To be a homogeneous Poisson process with rate $\lambda$, the process satisfies five foundational postulates: starting at zero, having independent and stationary increments, orderliness where single arrivals scale with $\lambda h$, and negligible simultaneous batch arrivals—from which zero arrivals in window $h$ follows as $1 - \lambda h + o(h)$.  
  > Solving the differential-difference equations yields $P_n(t) = \frac{(\lambda t)^n}{n!} e^{-\lambda t}$. Moreover, from $P(T_1 > t) = P(N(t)=0) = e^{-\lambda t}$, inter-arrival times are i.i.d. Exponential($\lambda$), whose memoryless property ensures queue occupancy $X(t)$ is a continuous-time Markov birth-death process."*

---

### Slide 4: Mathematical Modeling: State Transition Diagram & Detailed Balance
* **Visual**:
  * Continuous-Time Birth-Death CTMC over queue occupancy $\{X(t), t \ge 0\}$: States $(0) \leftrightarrow (1) \leftrightarrow (2) \leftrightarrow \dots \leftrightarrow (n) \leftrightarrow (n+1) \dots$ ($M/M/1/\infty/\infty/\text{FCFS}$)
  * Forward transition rates (Births / Joining): $\lambda_0 = \lambda, \lambda_1 = \lambda/2, \lambda_2 = \lambda/3, \dots, \lambda_n = \frac{\lambda}{n+1}$.
  * Backward transition rates (Deaths / Services): $\mu_n = \mu$ for $n \ge 1$ (single server, independent of arrivals).
  * Joining probability equation: $b_n = \frac{1}{n+1}$ (balking probability $1 - b_n = \frac{n}{n+1}$).
  * Kolmogorov forward equations ($p_n(t) = P(X(t)=n)$) at steady state ($\frac{dp_n}{dt} = 0$) $\implies$ Detailed Balance Equation: $\lambda_n P_n = \mu P_{n+1} \implies P_{n+1} = \frac{\rho}{n+1} P_n$.
* **Time**: 4:45 – 6:00 (1.25 min)
* **Speaker Script**:
  > *"Now let us incorporate customer impatience into the queueing dynamics.  
  > We have a single server ($c=1$, infinite capacity and FCFS discipline) with Poisson potential arrivals at rate $\lambda$ and independent exponential service times at rate $\mu$.  
  > When an arriving customer observes $X(t) = n$ customers already in the system, they join with probability $b_n = \frac{1}{n+1}$ and balk with probability $\frac{n}{n+1}$.  
  > As queue length $n$ grows, the effective arrival rate throttles down as $\frac{\lambda}{n+1}$, while the server operates at constant rate $\mu$.  
  > Setting the Kolmogorov forward equations to zero in steady state yields the detailed balance relation $\lambda_n P_n = \mu P_{n+1}$, giving $P_{n+1} = \frac{\rho}{n+1} P_n$."*

---

### Slide 5: Steady-State Derivation: The Poisson Invariant Measure
* **Visual**:
  * Step-by-step derivation:
    $$P_n = P_0 \prod_{i=1}^n \frac{\lambda}{i\mu} = P_0 \frac{\rho^n}{n!}$$
    $$\sum_{n=0}^\infty P_n = 1 \implies P_0 \sum_{n=0}^\infty \frac{\rho^n}{n!} = P_0 e^\rho = 1 \implies P_0 = e^{-\rho}$$
    $$P_n = \frac{e^{-\rho} \rho^n}{n!}, \quad n = 0, 1, 2, \dots$$
  * Highlight Box: **Steady-state queue occupancy is identically Poisson distributed with parameter $\rho = \lambda/\mu$!**
* **Time**: 6:00 – 7:00 (1 min)
* **Speaker Script**:
  > *"Applying this recursive relation from state $0$, the probability of state $n$ simplifies to $P_0 \frac{\rho^n}{n!}$.  
  > When we normalize the distribution by summing all probabilities to 1, we encounter the infinite series $\sum \frac{\rho^n}{n!}$, which is the elementary Taylor series expansion of $e^\rho$.  
  > Therefore, the normalization constant is $P_0 = e^{-\rho}$, yielding the steady-state probability mass function $P_n = \frac{e^{-\rho} \rho^n}{n!}$.  
  > This is an extraordinary result: under state-dependent joining probability $b_n = \frac{1}{n+1}$, the steady-state occupancy of an $M/M/1$ queue is exactly identical to a Poisson distribution with mean $\rho = \lambda/\mu$!"*

---

### Slide 5B: Stationarity & Unconditional Stability Analysis
* **Visual**:
  * **Definitions**:
    * **Stationary**: $p_n(t) = P(X(t)=n) \to P_n$ time-invariant equilibrium with $\sum_{n=0}^\infty P_n = 1$.
    * **Stable**: Queue backlog stays finite: $P_0 > 0$ (empties regularly), $\sum P_n / P_0 < \infty$, and $L = \mathbb{E}[X] < \infty$.
  * **Standard $M/M/1$ Queue (No Balking)**:
    $$\sum_{n=0}^\infty P_n = P_0 \sum_{n=0}^\infty \rho^n \quad (\text{Geometric Series})$$
    * Converges if and only if $\rho < 1$. If $\rho \ge 1$, series diverges ($P_0 = 0, L = \infty$) and queue explodes.
  * **$M/M/1$ Queue with Balking ($b_n = \frac{1}{n+1}$)**:
    $$\sum_{n=0}^\infty P_n = P_0 \sum_{n=0}^\infty \frac{\rho^n}{n!} = P_0 e^\rho \quad (\text{Exponential Series})$$
    * Ratio $\frac{\lambda_n}{\mu} = \frac{\rho}{n+1} \to 0 \implies R = \infty$; finite for all $\rho \in (0, \infty)$; $P_0 = e^{-\rho} > 0$ and $L = \rho < \infty$.
* **Time**: 7:00 – 8:15 (1.25 min)
* **Speaker Script**:
  > *"Next, let us clarify what stationarity and stability mean mathematically, and prove why the balking queue is unconditionally stable.  
  > A system is stationary when transient state probabilities $p_n(t)$ settle to a time-invariant equilibrium summing to 1, and stable when the queue does not grow indefinitely—requiring a strictly positive idle probability $P_0 > 0$ and a finite mean backlog $L < \infty$.  
  > In a standard $M/M/1$ queue without balking, the normalization sum is a geometric series $\sum \rho^n$, which diverges whenever $\rho \ge 1$, giving $P_0=0$ and infinite backlog.  
  > In our balking queue, the sum is the exponential series $\sum \frac{\rho^n}{n!} = e^\rho$, where $\lambda_n/\mu = \rho/(n+1) \to 0$ gives an infinite radius of convergence. Thus, $P_0 = e^{-\rho} > 0$ and mean queue length $L = \rho < \infty$ hold for EVERY finite $\rho \in (0, \infty)$—rendering the queue stationary and unconditionally stable!"*

---

### Slide 6: Classical Paradigm: Maximum Likelihood Estimation (MLE)
* **Visual**:
  * Statistical sampling assumption: $X_1, \dots, X_n \stackrel{\text{i.i.d.}}{\sim} \text{Poisson}(\rho)$ from spaced steady-state epochs.
  * Likelihood equation: $L(\rho | X) = \frac{e^{-n\rho} \rho^{\sum x_i}}{\prod x_i!}$
  * Estimator: $\hat{\rho}_{\text{MLE}} = \frac{1}{n} \sum_{i=1}^n x_i = \bar{x}$ (with $\ell''(\rho) = -\frac{y}{\rho^2} < 0$ for $y > 0$; $\hat{\rho}=0$ if $y=0$)
  * Statistical properties bullet points:
    * Unbiased: $\mathbb{E}[\hat{\rho}] = \rho$
    * Variance: $\text{Var}(\hat{\rho}) = \frac{\rho}{n}$ (Achieves Cramér-Rao Lower Bound exactly)
    * Limitation: Point estimate only; no prior incorporation; vulnerable to measurement noise.
* **Time**: 6:30 – 8:00 (1.5 min)
* **Speaker Script**:
  > *"Now, how do we estimate $\rho$ from observations?  
  > Under the classical framework, assuming $n$ sufficiently spaced steady-state snapshots $x_1, \dots, x_n$ form an i.i.d. Poisson($\rho$) sample, differentiating the log-likelihood gives $\hat{\rho}_{\text{MLE}} = \bar{x}$, with negative second derivative $-y/\rho^2 < 0$ confirming a unique global maximum.  
  > Mathematically, the MLE is elegant: it is strictly unbiased and achieves the Cramér-Rao lower bound with variance $\rho/n$.  
  > However, in practical engineering, classical MLE has severe limitations: it provides no mechanism to incorporate prior operational knowledge, provides no exact finite-sample uncertainty distribution, and as we will show later, degrades rapidly when telemetry sensors introduce measurement noise."*

---

### Slide 7: Bayesian Paradigm: Symmetric vs. Asymmetric Loss Functions
* **Visual**:
  * Comparison Plot / Formulas:
    * **SELF (Squared Error Loss)**: $L(\hat{\rho}, \rho) = (\hat{\rho} - \rho)^2 \implies \hat{\rho}_{\text{SELF}} = \mathbb{E}[\rho | x]$
    * **PLF (Precautionary Loss)**: $L(\hat{\rho}, \rho) = \frac{(\hat{\rho} - \rho)^2}{\hat{\rho}} \implies \hat{\rho}_{\text{PLF}} = \sqrt{\mathbb{E}[\rho^2 | x]}$
  * Visual curve of PLF approaching infinity as $\hat{\rho} \to 0$.
* **Time**: 8:00 – 9:30 (1.5 min)
* **Speaker Script**:
  > *"This brings us to Bayesian inference. In Bayesian statistics, the choice of loss function reflects operational penalties.  
  > Traditional estimation uses the Squared Error Loss Function (SELF), which penalizes overestimation and underestimation symmetrically. Under SELF, the Bayes estimator is the posterior mean.  
  > But consider a hospital or server cluster: if you overestimate traffic intensity, you provision a bit of extra capacity—a minor economic cost. But if you underestimate traffic intensity, servers crash, queues overflow, and patients are left unattended!  
  > To address this, we implemented the Precautionary Loss Function (PLF). As the estimate approaches zero, the loss shoots to infinity. The resulting estimator, $\sqrt{\mathbb{E}[\rho^2|x]}$, is strictly conservative, providing a mathematically guaranteed safety buffer against underestimating congestion."*

---

### Slide 8: Bayesian Priors & Posterior Derivations
* **Visual**:
  * Three Priors Comparison Table:
    1. **Conjugate Gamma Prior**: $\tau(\rho) \propto \rho^{a-1} e^{-b\rho} \implies \rho|x \sim \text{Gamma}(a + y, b + n)$.
       * $\hat{\rho}_{\text{SELF}} = \frac{a+y}{b+n}$, $\hat{\rho}_{\text{PLF}} = \frac{\sqrt{(a+y)(a+y+1)}}{b+n}$.
    2. **Jeffreys Non-Informative Prior**: $\tau(\rho) \propto \rho^{-1/2} \implies \rho|x \sim \text{Gamma}(y + 0.5, n)$.
    3. **Inverted Beta Prior**: Closed-form involving Tricomi's Hypergeometric function $U(a, b, z)$.
  * Formula for Negative Binomial Posterior Predictive Distribution $P(M=m|x)$.
* **Time**: 9:30 – 11:30 (2 mins)
* **Speaker Script**:
  > *"To evaluate the impact of prior beliefs, we investigated three distinct prior distributions:  
  > First, the conjugate Gamma prior with hyperparameters $a$ and $b$. Because the likelihood is Poisson, the posterior is analytically conjugate—a Gamma distribution with shape $a+y$ and rate $b+n$. This gives closed-form expressions for both SELF and PLF estimators.  
  > Second, the Jeffreys objective prior, derived from the Fisher Information, which provides a non-informative baseline that remains invariant under reparameterization.  
  > Third, the Inverted Beta prior, whose posterior expectation involves confluent hypergeometric functions, offering flexibility for bounded parameter spaces.  
  > Furthermore, we derived the posterior predictive distribution, proving that future queue backlog follows a Negative Binomial distribution, allowing operators to forecast future queue lengths with exact probability bounds."*

---

### Slide 9: Machine Learning Paradigm: Estimating from Observable Telemetry
* **Visual**:
  * Feature Engineering Architecture:
    * Raw queue length sequence: $x_1, x_2, \dots, x_n$
    * Extracted Features: Mean, Variance, Asymmetry ($\bar{x} - \text{median}$), Idle State Ratio ($\hat{P}_0$), Congestion Probability ($\hat{P}_{\ge 2}$), Max Backlog, Lag-1 Autocorrelation, Rolling Averages.
  * Model Suite: Linear Regression, Decision Tree, Random Forest, Multi-Layer Perceptron (64–32–16 units).
* **Time**: 11:30 – 13:00 (1.5 min)
* **Speaker Script**:
  > *"Now let us turn to the third paradigm: Machine Learning.  
  > Both classical MLE and Bayesian estimation assume the observer knows that arrivals are Poisson and service is exponential. But what if you don't know the underlying stochastic process? What if all you have is a logging table of queue lengths over time?  
  > We engineered a 10-dimensional feature pipeline that captures temporal dynamics: rolling averages, variance, idle probability, and lag-1 autocorrelation.  
  > We then trained a hierarchy of models—from baseline Linear Regression and Decision Trees to ensemble Random Forests and deep Multi-Layer Perceptrons—to predict $\rho$ purely from observable queue dynamics."*

---

### Slide 10: Experimental Methodology & Simulation Pipeline
* **Visual**:
  * Flowchart: Synthetic Queue Generator $\to$ 5,000 Monte Carlo Replications $\to$ Parameter Grid ($\rho \in \{0.2, 0.5, 0.8\}$, $n \in \{10, 20, 50, 100, 200\}$) $\to$ Model Evaluation $\to$ Metrics (MSE, Bias, Variance, 95% Coverage, Runtime).
* **Time**: 13:00 – 14:00 (1 min)
* **Speaker Script**:
  > *"To benchmark these paradigms rigorously, we built an end-to-end simulation testbed in Python.  
  > We simulated stationary queue traces with balking across $5,000$ independent Monte Carlo replications per condition for classical and Bayesian estimators, alongside $2,000$ sequences per condition for ML benchmarking across low traffic ($\rho=0.2$), moderate traffic ($\rho=0.5$), and heavy traffic ($\rho=0.8$).  
  > We evaluated sample sizes from small ($n=10$) to large ($n=200$), measuring Mean Squared Error, Bias, 95% Credible/Confidence Interval coverage, and computational runtime."*

---

### Slide 11: Results: Classical MLE Convergence Dynamics
* **Visual**:
  * Embed `fig1_mle_convergence.png`: Line plot showing MSE decreasing smoothly with sample size $n$ for $\rho=0.2, 0.5, 0.8$.
  * Key stats: At $\rho=0.2$, MSE drops from $0.0198$ ($n=10$) to $0.0010$ ($n=200$). At $\rho=0.8$, MSE drops from $0.0800$ to $0.0040$.
* **Time**: 14:00 – 15:30 (1.5 min)
* **Speaker Script**:
  > *"Our first empirical finding validates classical MLE theory.  
  > As seen in Figure 1, the MLE displays asymptotic consistency: the Mean Squared Error drops inversely with sample size across all traffic intensities.  
  > Notice also the effect of traffic intensity: the MSE for $\rho=0.8$ is four times higher than for $\rho=0.2$. Because the queue state is Poisson distributed, the variance equals the mean ($\sigma^2 = \rho$). Hence, higher congestion inherently brings greater sample variance, requiring larger sample sizes to attain equivalent precision."*

---

### Slide 12: Results: Bayesian Estimators & Loss Function Trade-offs
* **Visual**:
  * Embed `fig2_bayesian_loss_functions.png`: Two subplots for Gamma(1,1) at $\rho=0.2$:
    * Left: MSE comparison of SELF vs. PLF ($0.0216$ vs. $0.0297$ at $n=10$).
    * Right: Bias comparison showing positive conservatism of PLF ($+0.1136$ vs. $+0.0721$ at $n=10$).
* **Time**: 15:30 – 16:30 (1 min)
* **Speaker Script**:
  > *"Figure 2 illustrates the difference between symmetric and asymmetric loss functions for the Gamma(1,1) prior at $\rho=0.2$.  
  > Looking at the left plot, SELF achieves consistently lower MSE than PLF ($0.0216$ versus $0.0297$ at $n=10$). This is expected, as SELF is mathematically designed to minimize squared deviations.  
  > However, looking at the right plot reveals why PLF is invaluable in practice: PLF intentionally introduces a positive bias at small sample sizes. When data is scarce ($n=10$), PLF yields a mean estimate of $0.3136$ (bias $+0.1136$) instead of $0.20$. It overestimates traffic intensity to protect the system against under-provisioning."*

---

### Slide 12B: Results: Contrasting Three Priors and Two Loss Functions
* **Visual**:
  * Embed `fig10_priors_loss_comparison.png`:
    * **Panel (a)**: Small-sample MSE ($n=10$) under SELF across $\rho \in \{0.2, 0.5, 0.8\}$ for Classical MLE, Jeffreys, Gamma(1,1), Gamma(0.4,1), InvBeta(1,1), and InvBeta(2,2).
    * **Panel (b)**: Bias and MSE comparison of SELF vs. PLF across all three prior families at $\rho=0.5, n=10$.
  * Summary takeaways:
    * **Jeffreys ($\propto \rho^{-1/2}$)**: Non-informative baseline; lifts 95% CI coverage at $n=10$ from MLE's under-covering $86\text{--}90\%$ up to $93.1\text{--}98.5\%$.
    * **Gamma ($a,b$)**: Analytical conjugacy ($\sim 0.3\text{ ms}$ runtime); tuned $\text{Gamma}(0.4, 1)$ lowers MSE at low/moderate traffic ($0.0167$ at $\rho=0.2$, $0.0408$ at $\rho=0.5$).
    * **Inverted Beta ($a,b$)**: Heavy-tailed shrinkage yields the lowest small-sample MSE ($0.0370$ vs. MLE $0.0494$ at $\rho=0.5$; $0.0651$ vs. $0.0810$ at $\rho=0.8$), trading off quadrature runtime ($\sim 1.9\text{ s}$).
* **Time**: 16:30 – 17:45 (1.25 min)
* **Speaker Script**:
  > *"Figure 10 directly answers why we evaluated three distinct priors and two loss functions. Each prior contributes a specific operational capability when samples are small ($n=10$):  
  > First, the objective Jeffreys prior needs zero hyperparameters and fixes Classical MLE's small-sample under-coverage—lifting 95% interval coverage from $86\text{--}90\%$ up to $93\text{--}99\%$.  
  > Second, the conjugate Gamma prior gives closed-form analytical updates in $0.3$ milliseconds while cutting MSE when domain knowledge favors lower load, as in $\text{Gamma}(0.4,1)$.  
  > Third, the Inverted Beta prior provides the strongest small-sample variance shrinkage—achieving the lowest MSE at $\rho=0.5$ ($0.0370$) and $\rho=0.8$ ($0.0651$)—at the cost of $1.9\text{ s}$ numerical quadrature.  
  > Finally, Panel (b) proves that across all three priors, SELF minimizes MSE while PLF adds a reliable $+0.04$ to $+0.10$ safety buffer."*

---

### Slide 12C: Results: 95% Interval Coverage & Estimation Bias
* **Visual**:
  * Embed `fig11_ci_coverage_and_bias.png`:
    * **Panel (a)**: 95% Interval Coverage Probability across sample sizes ($\rho=0.5$).
    * **Panel (b)**: Estimation Bias trajectories across MLE and Bayesian priors ($\rho=0.5$).
  * Highlights: Classical MLE Wald 95% CI under-covers at $n=10$ ($86.0\%\text{--}89.5\%$), while Bayesian Credible Intervals hold $93.1\%\text{--}100\%$ empirical coverage; SELF bias decays to $<0.004$ by $n=200$.
* **Time**: 17:15 – 17:45 (30 sec)
* **Speaker Script**:
  > *"Directly addressing our uncertainty quantification objective, Figure 11 compares 95% interval coverage and bias convergence. Although Classical MLE is unbiased in point estimation, its asymptotic normal 95% confidence interval under-covers severely at $n=10$—dropping to $87.3\%$ at $\rho=0.5$ and $86.0\%$ at $\rho=0.2$. Exact Bayesian posterior credible intervals solve this, sustaining $93\%$ to $100\%$ small-sample coverage while decaying bias toward zero as $n$ increases."*

---

### Slide 13: Results: Machine Learning Benchmark on Observable Features
* **Visual**:
  * Embed `fig3_ml_model_comparison.png`: Dual-panel comparative bar chart.
    * **Panel (a) Small Sample Regime ($n=10$)**: Direct MSE comparisons (values between $0.0242$ and $0.0920$).
    * **Panel (b) Large Sample Regime ($n=200$)**: Scaled MSE $(\times 10^{-3})$ (values between $0.53$ and $4.30$).
  * Highlight annotations:
    * Small sample ($n=10$): Neural Network ($0.0242$) and Random Forest ($0.0253$) outperform MLE ($0.0478$).
    * Large sample ($n=200$): Random Forest ($0.55 \times 10^{-3}$) and Decision Tree ($0.57 \times 10^{-3}$) outperform MLE ($2.75 \times 10^{-3}$) by over 5x!
* **Time**: 17:45 – 19:00 (1.25 min)
* **Speaker Script**:
  > *"Here is the headline result of the machine learning benchmark, shown in Figure 3 across two distinct sample regimes.  
  > Looking at Panel (a) for small sample sizes ($n=10$), machine learning models dramatically cut estimation error. For moderate traffic $\rho=0.5$, Neural Networks achieve an MSE of $0.0242$ and Random Forests achieve $0.0253$, cutting the classical MLE error of $0.0478$ by half. Under heavy congestion ($\rho=0.8$), classical MLE error surges to $0.0920$, whereas Decision Trees ($0.0275$) and Random Forests ($0.0282$) keep error below $0.0285$—a greater than 3-fold accuracy advantage!  
  > Looking at Panel (b) for large sample sizes ($n=200$), where values are scaled by $10^{-3}$, Random Forest achieves the lowest error at $0.55$ ($\rho=0.5$) and $0.53$ ($\rho=0.8$), outperforming classical MLE ($2.75$ and $3.98$) by 5 to 7.5 times.  
  > Why does machine learning win so decisively? Because classical MLE uses only the sample mean. Machine learning models extract non-linear regularizations across skewness, autocorrelation, and rolling variance, capturing patterns that first-moment estimators ignore."*

---

### Slide 14: Results: Sample Size Scaling & Feature Importance
* **Visual**:
  * Left: Embed `fig4_sample_size_scaling_ml.png` (MSE vs sample size for ML models).
  * Right: Embed `fig5_feature_importance.png` (Horizontal bar chart of top features).
  * Exact Random Forest importances: Mean Queue Length ($97.6\%$), Skewness Proxy ($0.9\%$), Autocorrelation Proxy ($0.4\%$), Max Queue Length ($0.3\%$), State Difference Variance ($0.2\%$).
* **Time**: 19:00 – 20:00 (1 min)
* **Speaker Script**:
  > *"In Figure 4, we observe how machine learning models scale with data volume: all models exhibit steep error reduction as sample size increases, with Neural Networks and ensemble trees outperforming purely linear models.  
  > In Figure 5, we inspected the Random Forest feature importances. Mean Queue Length naturally provides the primary $97.6\%$ anchor—confirming that first-moment information remains fundamental—while the remaining $2.4\%$ across skewness ($0.9\%$), lag-1 autocorrelation ($0.4\%$), maximum backlog ($0.3\%$), and state-jump variance ($0.2\%$) supplies the non-linear shrinkage adjustments that drive MSE well below raw MLE."*

---

### Slide 15: Results: Robustness Under Noise & Disturbances
* **Visual**:
  * Embed `fig7_robustness_analysis.png`: Grouped bar chart with Classical MLE, Bayesian SELF, Linear Regression, Random Forest, and Neural Network across 6 conditions.
  * Highlight callouts:
    * Baseline ($\rho=0.5, n=100$): MLE MSE = $0.0050$ (unrounded $0.004971$).
    * Poisson Noise ($\lambda_{\text{noise}} = 0.5$): Classical MLE surges to $0.2570$ (+5,070% unrounded surge / 51.7-fold increase) and Bayes SELF to $0.2568$.
    * Mathematical Justification: $\mathbb{E}[\bar{x}] = 0.5 + 0.5 = 1.0 \implies \text{Bias}^2 = 0.250$, plus $\text{Var} = 1.0/100 = 0.010 \implies \text{MSE} \approx 0.260$.
    * ML resilience: Neural Net ($0.0839$) and Random Forest ($0.0859$) cut Classical MLE error by 67.4%.
* **Time**: 20:00 – 21:15 (1.25 min)
* **Speaker Script**:
  > *"In real-world deployments, sensors drop packets, people counters make errors, and customer patience fluctuates. To test resilience, we perturbed observations with Poisson measurement noise and balking shifts, as shown in Figure 7 where Classical MLE is explicitly evaluated alongside Bayesian and ML models.  
  > Under severe sensor noise ($\lambda_{\text{noise}} = 0.5$), Classical MLE MSE surges from $0.004971$ (rounded $0.0050$) to $0.257011$ (rounded $0.2570$)—a $+5,070\%$ or $51.7$-fold increase! Why is this huge surge completely expected mathematically? Because MLE equals the raw sample mean $\bar{x}$, independent Poisson noise adds $+0.5$ directly to the expected reading ($\mathbb{E}[\bar{x}] = 1.0$). The squared bias alone equals $(0.5)^2 = 0.250$, plus sampling variance $1.0/100 = 0.010$, giving a theoretical MSE of $0.260$—matching our $0.2570$ observation almost identically. Bayesian SELF breaks down identically at $0.2568$.  
  > By contrast, Neural Networks ($0.0839$) and Random Forests ($0.0859$) absorb the perturbation and cut Classical MLE error by 67.4%, using multi-feature telemetry cues that remain informative under additive noise."*

---

### Slide 15B: Core Paper Validation vs. Independent Simulation
* **Visual**:
  * Embed `fig9_paper_vs_simulation.png`: Two-panel validation benchmark.
    * **Panel (a) Classical MLE Replication**: Log-log MSE scaling comparing Ammar et al. (Table 1) vs. our Monte Carlo simulations across all 15 conditions.
    * **Panel (b) Machine Learning Benchmark**: Model-by-model MSE comparison at $\rho=0.5, n=10$ between the paper (Table 11) and our simulation.
* **Time**: 21:15 – 22:15 (1 min)
* **Speaker Script**:
  > *"To ensure academic rigor, we performed a direct comparative validation between our simulation data and the published results in Ammar et al. (2025), shown in Figure 9.  
  > In Panel (a), on a log-log scale, our simulation data points trace the paper's published curves across all three traffic intensities ($\rho = 0.2, 0.5, 0.8$) and five sample sizes. All relative MSE deviations remain below $5\%$ across every condition—ranging from $-4.25\%$ to $+1.25\%$—and converge to exact $0.00\%$ agreement at $n=200$ (and $n \ge 50$ for $\rho=0.8$).  
  > In Panel (b), we benchmark the machine learning models. Both the paper and our independent simulation confirm the central finding: machine learning models operating strictly on observable telemetry consistently outperform Classical MLE and Bayesian baselines, with deep Neural Networks and Random Forests leading the benchmark."*

---

### Slide 16: Computational Efficiency & Latency Benchmark
* **Visual**:
  * Embed `fig8_computational_efficiency.png`: Bar chart of runtime across methods ($n=50, 100, 200$).
  * Table ($n=200$): MLE ($0.02\text{ ms}$), Neural Net ($0.05\text{ ms}$), Analytic Bayes Gamma ($0.29\text{ ms}$), Random Forest ($0.54\text{ ms}$), Bayesian Inverted Beta Quadrature ($1.91\text{ s}$).
* **Time**: 22:15 – 23:00 (45 sec)
* **Speaker Script**:
  > *"In operational environments, inference latency is a critical constraint.  
  > Classical MLE ($0.02\text{ ms}$), Neural Network inference ($0.05\text{ ms}$), and analytical Bayesian Gamma updates ($0.29\text{ ms}$) execute in sub-millisecond time, with Random Forest ensembles taking $0.54\text{ ms}$.  
  > In contrast, non-conjugate Bayesian estimation with Inverted Beta priors requires numerical quadrature, taking approximately $1.91\text{ seconds}$ per batch—over $6,500$ times slower than analytical Gamma updates. For real-time traffic control, machine learning and conjugate Bayesian models offer ideal throughput."*

---

### Slide 17: The Accuracy vs. Interpretability Trade-off Matrix
* **Visual**:
  * 2x2 Quadrant Chart:
    * X-axis: Interpretability & Formal Uncertainty (Low $\to$ High)
    * Y-axis: Predictive Accuracy & Noise Robustness (Low $\to$ High)
  * Placement:
    * Classical MLE: High Interpretability, Moderate Accuracy
    * Bayesian (SELF/PLF): High Interpretability, High Uncertainty Quantification, Good Accuracy
    * Machine Learning: Black-Box Interpretability, Superior Accuracy & Robustness
* **Time**: 22:00 – 23:00 (1 min)
* **Speaker Script**:
  > *"This brings us to the central synthesis of our project: the fundamental trade-off between accuracy and interpretability.  
  > Machine learning achieves the highest accuracy and greatest resilience to real-world noise, but acts as a black box.  
  > Bayesian inference provides complete probabilistic transparency, certified credible intervals, and risk-averse loss functions like PLF, but requires explicit distributional assumptions.  
  > Classical MLE provides the fastest, simplest baseline when data is pristine."*

---

### Slide 18: Operational Decision Framework
* **Visual**:
  * Flowchart for System Engineers:
    * *Is data pristine and latency strictly embedded micro-scale?* $\to$ **Use Classical MLE**.
    * *Is domain prior knowledge available or risk of underestimating fatal (ICU/Emergency)?* $\to$ **Use Bayesian PLF**.
    * *Is telemetry noisy, non-Markovian, and data abundant?* $\to$ **Use Random Forest / Neural Networks**.
    * *Best of both worlds?* $\to$ **Deploy Hybrid Bayesian Neural Networks (BNNs)**.
* **Time**: 23:00 – 24:00 (1 min)
* **Speaker Script**:
  > *"From these insights, we formulated an operational decision guide:  
  > For IoT devices and ultra-low-power microcontrollers, use Classical MLE.  
  > For mission-critical systems like emergency healthcare or high-reliability cloud SLAs, use Bayesian inference with Precautionary Loss to guarantee capacity margins.  
  > For complex data streams with measurement imperfections, use Random Forests or Neural Networks.  
  > And for enterprise systems requiring both deep accuracy and certified uncertainty bounds, hybrid Bayesian Neural Networks represent the optimal state-of-the-art frontier."*

---

### Slide 19: Future Work & Research Extensions
* **Visual**:
  * **Queueing Theory Extensions**:
    1. **Customer Reneging ($M/M/1+M$)**: Abandonment after joining queue with patience $T_r \sim \text{Exp}(\theta)$, modifying backward rates to $\mu + (n-1)\theta$ and yielding non-Poisson stationary laws.
    2. **Multi-Server Queues ($M/M/c$)** & **Non-Markovian ($M/G/1, G/M/1$)** systems.
  * **Algorithmic & Applied Frontiers**:
    3. **Time-Varying Traffic ($\lambda(t)$)** via online Bayesian/Kalman updates.
    4. **Hybrid Bayesian Neural Networks (BNNs)** for simultaneous noise robustness and uncertainty bounds.
    5. **Real-World Telemetry Validation** (hospital ER, cloud ingress logs).
* **Time**: 24:00 – 24:45 (45 sec)
* **Speaker Script**:
  > *"For future work, we highlight several natural extensions. First, beyond arriving customers who balk, real-world queues experience customer reneging—abandonment after joining when waiting time exceeds a patience threshold—which alters departure rates and requires generalized estimators. Second, extending our benchmark to multi-server $M/M/c$ queues, non-Markovian service times, and non-stationary arrival streams using Hybrid Bayesian Neural Networks represents an exciting path toward real-world hospital and cloud deployments."*

---

### Slide 20: Summary, Deliverables & Q&A
* **Visual**:
  * Four Accomplishments: Stationarity/stability theory, Python simulator + 10-feature pipeline, $5,000$-replication MC assessing MSE, bias & 95% CI coverage + ML + stress benchmarks, 11 publication-grade figures (LaTeX Report PDF, Beamer Slides PDF, Speaker Script).
  * Thank You! Questions & Discussion.
* **Time**: 24:45 – 25:00 (15 sec)
* **Speaker Script**:
  > *"Thank you very much for your time, Professor and Dr. Nitin, and the committee. We now welcome your questions and discussion."*

---

## Anticipated Committee Questions & How to Answer Them

### Q1: *"Why does the M/M/1 queue with balking result in an exact Poisson distribution for system state, whereas a standard M/M/1 queue has a Geometric distribution?"*
* **Answer**:
  > *"In a standard $M/M/1$ queue, arrival rate $\lambda$ is constant regardless of state, so transition balance gives $P_n = \rho^n P_0$, leading to a geometric series $(1-\rho)\rho^n$.  
  > In our balking model, customer arrival is throttled by joining probability $b_n = \frac{1}{n+1}$. Therefore, effective arrival rate at state $n-1$ is $\frac{\lambda}{n}$.  
  > When we multiply the balance terms, we get $\prod_{i=1}^n \frac{\lambda}{i\mu} = \frac{\rho^n}{n!}$.  
  > When normalized, $\sum \frac{\rho^n}{n!} = e^\rho$, which gives $P_0 = e^{-\rho}$ and $P_n = \frac{e^{-\rho}\rho^n}{n!}$—the exact probability mass function of a Poisson distribution."*

### Q2: *"Why did the Neural Network achieve a lower MSE than the Maximum Likelihood Estimator on observable data, when MLE is known to be the Minimum Variance Unbiased Estimator (MVUE) for Poisson data?"*
* **Answer**:
  > *"That is an insightful question, Professor. Under classical statistics, if you know with $100\%$ certainty that observations are pure i.i.d. Poisson variates, the sample mean achieves the Cramér-Rao lower bound.  
  > However, in our ML evaluation, the input was not isolated i.i.d. points, but sequential temporal queue length traces. In sequential data, the network uses multi-feature vectors—including skewness, lag-1 autocorrelation, max backlog, and state-difference variance. By learning non-linear shrinkage adjustments across these features, the Neural Network trades a tiny amount of bias for substantially lower variance, achieving a lower total Mean Squared Error."*

### Q3: *"Why is there a +5,070% MSE surge in Classical MLE under $\lambda_{\text{noise}}=0.5$, and how is that mathematically justifiable?"*
* **Answer**:
  > *"The surge is completely exact mathematically. In baseline clean conditions at $\rho=0.5, n=100$, Classical MLE has $\text{MSE} = 0.004971$ (rounded to $0.0050$). When independent Poisson sensor noise with $\lambda_{\text{noise}} = 0.5$ is added, MLE simply computes the raw sample mean, so $\mathbb{E}[\hat{\rho}_{\text{MLE}}] = 0.5 + 0.5 = 1.0$. This introduces an uncorrected bias of $+0.5$, whose squared bias alone is $(0.5)^2 = 0.250$, plus variance $1.0/100 = 0.010$, predicting an MSE of $0.260$. Our simulated MSE is $0.257011$, which is $(0.257011 - 0.004971)/0.004971 = +5,070\%$, or a $51.7$-fold increase."*

### Q4: *"Why did you use three different Bayesian priors and two loss functions?"*
* **Answer**:
  > *"Each prior solves a different operational scenario at small sample sizes ($n=10$). Jeffreys' prior provides an objective, zero-hyperparameter baseline that lifts 95% interval coverage from MLE's under-covering $86\text{--}90\%$ up to $93\text{--}99\%$. The conjugate Gamma prior executes analytically in $0.3\text{ ms}$ and lets engineers incorporate domain expectations like low-traffic tuning. The Inverted Beta prior applies heavy-tailed shrinkage to achieve the lowest small-sample MSE ($0.0370$ vs. MLE $0.0494$ at $\rho=0.5$), though at higher numerical quadrature cost ($1.9\text{ s}$). Similarly, SELF minimizes MSE under symmetric cost, while PLF systematically adds a precautionary positive bias ($+0.04$ to $+0.10$) whenever underestimating queue demand risks system collapse."*

### Q5: *"When should an operational engineer prefer the Precautionary Loss Function (PLF) over the standard Squared Error Loss Function (SELF)?"*
* **Answer**:
  > *"An engineer should choose PLF whenever the cost of underestimating system demand is significantly higher than the cost of overestimating it.  
  > Under SELF, an error of $-0.2$ and $+0.2$ carry identical penalties. But in hospital ICU capacity planning or high-frequency trading gateways, underestimating traffic by $20\%$ means patient turnaways or network crashes, whereas overestimating by $20\%$ merely means spinning up an extra virtual server.  
  > PLF naturally penalizes underestimation asymptotically towards infinity as the estimate nears zero, yielding a conservative estimate that guarantees an operational safety margin."*
