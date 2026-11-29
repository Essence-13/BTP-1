# 30-Minute Defense Slide Deck & Verbatim Speaker Script (45 Slides)

**Project Title**: Traffic Intensity Estimation in Impatient $M/M/1$ Queues  
**Decks Generated**:
- PowerPoint (Animated + Transitions + Embedded Notes): `presentation/BTP_Final_Defense.pptx`
- Interactive Animated HTML5 Deck (Transitions + Fragment Builds + Timer/Notes): `presentation/slides.html`
- LaTeX Beamer PDF (45 Slides with Transitions): `presentation/presentation.pdf`

**Context**: B.Tech. Project Final Defense — Semester 7, Academic Year 2026-27  
**Target Duration**: 25–27 Minutes Presentation + 3–5 Minutes Committee Q&A (Total 30:00)  
**Team**: Sachin Kumar Sah (2023UMA0234), Nishchay Chaudhary (2023UMA0226)  
**Supervisor**: Dr. Nitin | **Department of Mathematics and Computing, Indian Institute of Technology, Jammu**  
**Core Paper**: Ammar, Das, & Al Harbi (*Applied Soft Computing*, 2025) | **Textbooks**: Ross (2014), Gross et al. (2008)

---

## Slide-by-Slide Content, Visual Guide & Speaker Script (Slides 1–45)

### Slide 1: Traffic Intensity Estimation in Impatient M/M/1 Queues
* **Section**: Title & Overview | **Time Window**: 0:00 - 0:45 | **Transition**: `fade`
* **Visual Summary**:
  * Subtitle: Benchmarking Classical MLE, Bayesian Priors, and Machine Learning under Customer Balking
  * B.Tech. Project Final Defense — Semester 7, Academic Year 2026-27
  * Team: Sachin Kumar Sah (2023UMA0234)  |  Nishchay Chaudhary (2023UMA0226)
  * Supervisor: Dr. Nitin
  * Department of Mathematics and Computing  |  Indian Institute of Technology, Jammu
  * Core Paper: Ammar, Das, & Al Harbi (Applied Soft Computing, 2025)   |   Books: Ross (2014), Gross et al. (2008)
  * November 2026
* **Speaker Script**:
  > *"Good afternoon, respected committee members and Dr. Nitin. Welcome to our B.Tech. Project final defense from the Department of Mathematics and Computing, IIT Jammu. Over the next 30 minutes, we present the complete stochastic theory, simulation code, Monte Carlo evaluation, paper validation, and operational takeaways for traffic intensity estimation in M/M/1 queues with customer balking."*

---

### Slide 2: Presentation Roadmap (30-Minute Defense)
* **Section**: Overview | **Time Window**: 0:45 - 1:30 | **Transition**: `push`
* **Visual Summary**:
  * **Part I: Theory & Simulation (Slides 1-19)**:
    * Slides 3-4: Operational Balking Motivation & Objectives
    * Slides 5-8: Poisson Process, Differential Derivations & Exp Inter-Arrivals (Ross, 2014)
    * Slides 9-13: 9 Model Assumptions, Flow Balance, Stationarity & Stability Proof (Gross et al., 2008)
    * Slides 14-19: Discrete-Event Queue Simulator, Snapshot Sampling, 10-Feature Pipeline & Code
  * **Part II: Estimators, Findings & Q&A (Slides 20-45)**:
    * Slides 20-25: Classical MLE Concavity, Bayesian Priors (SELF/PLF), ML Architectures & Code
    * Slides 26-32: Classical Convergence, Prior Contrasts & 95% CI Coverage Benchmarks
    * Slides 33-39: ML Telemetry, +5,070% Sensor Noise Proof, Paper Validation & Runtime
    * Slides 40-45: Appendix Tables 1-16, Decision Matrix, Future Work & Committee Q&A Bank
* **Speaker Script**:
  > *"Here is our 45-slide roadmap covering 30 minutes: Part I covers full stochastic theory referencing Ross (2014) and Gross et al. (2008), plus our discrete-event queue simulator and feature engineering code. Part II presents all estimator formulations, Bayesian vs. MLE vs. ML findings, full replication of all 16 tables in Ammar et al. (2025), and our decision framework."*

---

### Slide 3: Motivation: Why Classical Queueing Models Fail
* **Section**: Motivation | **Time Window**: 1:30 - 2:15 | **Transition**: `push`
* **Visual Summary**:
  * **Real-World Customer Balking**:
    * Fundamental parameter: traffic intensity ρ = λ / μ (arrival rate / service rate).
    * Standard M/M/1 assumes infinite patience and explodes when ρ ≥ 1 (L = ρ / (1 - ρ)).
    * Hospital ERs: crowded waiting rooms trigger patient walkouts, masking true clinical demand.
    * Cloud Ingress: load balancers throttle or drop TCP requests when queues saturate.
    * Call Centers: callers hang up upon hearing long estimated waiting times.
    * Ignoring balking severely underestimates latent arrival pressure!
  * **State-Dependent Balking Rule**:
    * Upon arrival, customer observes occupancy X(t) = n (including customer in service):
    * Joining probability:  b_n = 1 / (n + 1)
    * Balking probability:  1 - b_n = n / (n + 1)
    * • Empty system (n = 0): customer joins with certainty (b_0 = 1).
    * • Monotonically declines toward 0 as backlog n grows.
    * • +1 denominator prevents division by zero and yields exact Poisson equilibrium.
* **Speaker Script**:
  > *"In classical patient M/M/1 queues, arrivals join unconditionally and congestion blows up whenever ρ reaches 1. In hospitals, call centers, and cloud clusters, arrivals inspect current queue occupancy n and leave if it looks too long—balking. Following Haight (1957) and Ammar et al. (2025), joining probability is b_n = 1/(n+1)."*

---

### Slide 4: Project Scope, Progression & Core Objectives
* **Section**: Objectives | **Time Window**: 2:15 - 3:00 | **Transition**: `push`
* **Visual Summary**:
  * **Mid-Semester Baseline -> Final Comparative Benchmark**: Mid-Sem established Poisson postulates, exponential inter-arrivals, 9 assumptions, Poisson(ρ) flow balance, and MLE. Final Project extends this to Bayesian priors (SELF & PLF), ML regressors on sequence telemetry, noise stress tests, and all 16 Paper Tables.
  * **Objectives 1 & 2: Theory & Formulations**:
    * Derive stationary queue occupancy P_n = e^(-ρ) ρ^n / n! and prove stability for all ρ < ∞.
    * Implement Classical MLE, 3 Bayesian priors (Gamma, Jeffreys, Inverted Beta) under SELF & PLF, and 4 ML models (LR, DT, RF, MLP).
  * **Objectives 3 & 4: Benchmarks & Matrix**:
    * Execute 5,000-rep Monte Carlo benchmarks for MSE, bias, 95% CI coverage, noise/balking shifts, and latency.
    * Validate every numerical table (Tables 1-16) from Ammar et al. (2025) and build an engineering selection guide.
* **Speaker Script**:
  > *"Our Mid-Semester Report laid the theoretical foundation through Classical MLE. This Final Report completes all four objectives: unconditional stability proof, full Bayesian and ML pipelines, large-scale Monte Carlo evaluation, and a practical engineering decision matrix."*

---

### Slide 5: Counting Process & Five Poisson Postulates (Ross, 2014)
* **Section**: Stochastic Theory | **Time Window**: 3:00 - 3:45 | **Transition**: `wipe`
* **Visual Summary**:
  * **Counting Process & Zero-Arrival Law**:
    * Counting process {N(t), t ≥ 0} records potential arrivals in [0, t]:
    * • N(t) ∈ {0, 1, 2, ...}, non-decreasing: s < t => N(s) ≤ N(t).
    * • N(t) - N(s) counts potential arrivals inside (s, t].
    * Zero-Arrival Probability (derived from Axioms 4 & 5 via Total Probability):
    * P(N(t+h) - N(t) = 0) = 1 - [λh + o(h)] - o(h) = 1 - λh + o(h)  as h -> 0.
  * **Five Foundational Postulates (Ross, 2014)**:
    * 1. Initial Condition: N(0) = 0.
    * 2. Independent Increments: counts over disjoint intervals [t_{i-1}, t_i] are independent.
    * 3. Stationary Increments: distribution of N(t+h) - N(t) depends solely on duration h.
    * 4. One-Event Probability: P(N(t+h) - N(t) = 1) = λh + o(h) as h -> 0.
    * 5. Multiple-Event Probability: P(N(t+h) - N(t) ≥ 2) = o(h), where lim_{h->0} o(h)/h = 0.
* **Speaker Script**:
  > *"Following Sheldon Ross (2014) and our Mid-Sem report, potential arrivals form a homogeneous Poisson process N(t) governed by five postulates. By total probability, Axioms 4 and 5 directly imply the zero-arrival probability 1 - λh + o(h)."*

---

### Slide 6: Poisson PMF Derivation — Case n = 0 (Ross, 2014)
* **Section**: Stochastic Theory | **Time Window**: 3:45 - 4:30 | **Transition**: `fade`
* **Visual Summary**:
  * **Differential Equation for P_0(t) = P(N(t) = 0)**:
    * For zero arrivals in [0, t+h], there must be 0 arrivals in [0, t] AND 0 arrivals in (t, t+h].
    * By independent and stationary increments:
    * P_0(t+h) = P(N(t) = 0) · P(N(t+h) - N(t) = 0) = P_0(t)[1 - λh + o(h)] = P_0(t) - λh·P_0(t) + o(h)
    * Subtract P_0(t) and divide by h > 0:    [P_0(t+h) - P_0(t)] / h = -λ P_0(t) + o(h)/h
  * **Limit h -> 0 and Separable Solution**:
    * Taking h -> 0 gives:   dP_0(t)/dt = -λ P_0(t)
    * Separating variables:  dP_0 / P_0 = -λ dt   =>   ln P_0(t) = -λt + C
    * Applying initial condition P_0(0) = P(N(0) = 0) = 1 yields C = 0, hence:
    * P_0(t) = e^(-λt)
* **Speaker Script**:
  > *"To derive the Poisson mass function from the postulates, consider n=0. Using independent increments over [0, t] and (t, t+h], letting h shrink to 0 produces dP_0/dt = -λP_0(t), which integrates with P_0(0)=1 to P_0(t) = exp(-λt)."*

---

### Slide 7: Poisson PMF Derivation — General Case n ≥ 1
* **Section**: Stochastic Theory | **Time Window**: 4:30 - 5:15 | **Transition**: `fade`
* **Visual Summary**:
  * **Differential Equation for P_n(t) = P(N(t) = n)**:
    * State n at t+h occurs via mutually exclusive paths: (n in [0,t], 0 in h), (n-1 in [0,t], 1 in h), or ≥2 in h [prob o(h)]:
    * P_n(t+h) = P_n(t)[1 - λh + o(h)] + P_{n-1}(t)[λh + o(h)] + o(h)
    * Subtracting P_n(t), dividing by h, and taking h -> 0:
    * dP_n(t)/dt + λ P_n(t) = λ P_{n-1}(t)   ==>   d/dt [e^(λt) P_n(t)] = λ e^(λt) P_{n-1}(t)
  * **Mathematical Induction (P_n(0) = 0 for n ≥ 1)**:
    * Base Case (n = 1): d/dt [e^(λt) P_1(t)] = λ e^(λt) e^(-λt) = λ  =>  P_1(t) = (λt) e^(-λt).
    * Induction Step: assuming P_{n-1}(t) = [(λt)^(n-1) / (n-1)!] e^(-λt), integrating gives:
    * e^(λt) P_n(t) = ∫_0^t [λ^n s^(n-1) / (n-1)!] ds = (λt)^n / n!
    * Therefore:  P_n(t) = (λt)^n e^(-λt) / n!,   and for t = 1:  A = N(1) ~ Poisson(λ).
* **Speaker Script**:
  > *"For n ≥ 1, multiplying the linear differential-difference equation by integrating factor exp(λt) allows exact induction from n=1, proving N(t) follows Poisson(λt). Over unit time, potential arrivals follow Poisson(λ)."*

---

### Slide 8: Exponential Inter-Arrivals & Memoryless Property (Ross, 2014)
* **Section**: Stochastic Theory | **Time Window**: 5:15 - 6:00 | **Transition**: `fade`
* **Visual Summary**:
  * **Derivation of Exponential Inter-Arrivals**:
    * Let T_1 be time until 1st arrival, and T_i the time between (i-1)-th and i-th arrivals.
    * Event {T_1 > t} occurs iff zero arrivals occur in [0, t]:
    * P(T_1 > t) = P(N(t) = 0) = P_0(t) = e^(-λt),  t ≥ 0
    * CDF: F(t) = 1 - e^(-λt)   |   PDF: f(t) = dF/dt = λ e^(-λt)
    * By stationary & independent increments, T_1, T_2, ... ~ i.i.d. Exp(λ) with E[T_i] = 1/λ, Var(T_i) = 1/λ^2.
  * **Memorylessness & Markov Birth-Death Link**:
    * For any T ~ Exponential(r) and s, t ≥ 0:
    * P(T > s + t | T > s) = P(T > s + t) / P(T > s) = e^(-r(s+t)) / e^(-rs) = e^(-rt) = P(T > t).
    * • Elapsed waiting carries ZERO information about remaining wait time.
    * • Because both inter-arrival gaps and service times are Exponential, future queue evolution depends ONLY on current occupancy X(t) = n (Gross et al., 2008).
* **Speaker Script**:
  > *"From P_0(t) = exp(-λt), we immediately prove inter-arrival times T_i are i.i.d. Exponential(λ). Because exponential distributions are memoryless, system transitions depend only on current queue size n—making X(t) a birth-death Markov process."*

---

### Slide 9: Nine Structural Assumptions of the Queueing Model
* **Section**: Queueing Model | **Time Window**: 6:00 - 6:45 | **Transition**: `push`
* **Visual Summary**:
  * **Arrival, Balking & Service Structure**:
    * 1. Potential Arrivals: homogeneous Poisson stream N(t) at rate λ > 0 (Exp(λ) inter-arrivals).
    * 2. Joining / Balking Mechanism: observing occupancy X(t) = n, arrival joins w.p. b_n = 1/(n+1) [equiv. β_n in Ammar et al., 2025] and balks w.p. 1 - b_n = n/(n+1).
    * 3. Effective Arrival Rate: state-dependent birth rate λ_n = λ·b_n = λ/(n+1) for n ≥ 0.
    * 4. Service Process: i.i.d. Exponential(μ) durations with constant rate μ_n = μ > 0 for n ≥ 1.
  * **System Architecture & Equilibrium Regime**:
    * 5. Independence: potential arrival stream and service durations are mutually independent.
    * 6. Single Server: c = 1 server processes customers sequentially.
    * 7. Infinite Waiting Room: no physical buffer limit; losses come solely from customer balking.
    * 8. Infinite Calling Source & FCFS Discipline: served First-Come, First-Served.
    * 9. Steady-State Observation: system reaches long-run equilibrium P_n = lim_{t->∞} p_n(t). [Gross et al., 2008; Haight, 1957]
* **Speaker Script**:
  > *"Matching Section 4.5 of our Mid-Sem Report and Gross et al. (2008), these nine structural assumptions separate external Poisson potential arrivals at rate λ from accepted arrivals at state-dependent rate λ_n = λ/(n+1)."*

---

### Slide 10: State Transition Diagram & Forward Flow Balance
* **Section**: Queueing Model | **Time Window**: 6:45 - 7:30 | **Transition**: `fade`
* **Visual Summary**:
  * **Birth-Death Rate Structure over State X(t) ∈ {0, 1, 2, ...}**:
    * States:  (0)  <-- μ / λ -->  (1)  <-- μ / (λ/2) -->  (2)  <-- μ / (λ/3) -->  (3)  ...  (n)  <-- μ / (λ/(n+1)) -->  (n+1)
    * • Birth transitions (n -> n+1): customer joins with rate λ_n = λ/(n+1) -> throttles to 0 as n grows.
    * • Death transitions (n -> n-1): constant server completion rate μ for every occupied state n ≥ 1.
  * **Forward Equations & Steady-State Flow Balance (Gross et al., 2008)**:
    * Let p_n(t) = P(X(t) = n). Flow-in minus flow-out probability rate gives:
    * • n = 0:  dp_0(t)/dt = μ p_1(t) - λ_0 p_0(t)
    * • n ≥ 1:  dp_n(t)/dt = λ_{n-1} p_{n-1}(t) + μ p_{n+1}(t) - (λ_n + μ) p_n(t)
    * At steady state (dp_n/dt = 0, p_n(t) -> P_n), cut balance yields:  λ_n P_n = μ P_{n+1}  =>  P_{n+1} = [ρ/(n+1)] P_n.
* **Speaker Script**:
  > *"In our birth-death process, forward equations simply track probability flow into minus flow out of state n. Setting derivatives to zero at stationarity gives local flow balance: rate out λ_n P_n equals rate back μ P_{n+1}."*

---

### Slide 11: Steady-State Solution: Exact Poisson(ρ) Distribution
* **Section**: Queueing Model | **Time Window**: 7:30 - 8:15 | **Transition**: `fade`
* **Visual Summary**:
  * **Exact Poisson Equilibrium Derivation**:
    * Using P_{n+1} = [ρ / (n+1)] P_n with ρ = λ / μ:
    * P_1 = ρ P_0,   P_2 = (ρ^2 / 2!) P_0,   ...,   P_n = (ρ^n / n!) P_0.
    * Normalizing by total probability ∑_{n=0}^∞ P_n = 1:
    * P_0 · ∑_{n=0}^∞ (ρ^n / n!) = P_0 e^ρ = 1   ==>   P_0 = e^(-ρ).
    * Hence for all n = 0, 1, 2, ... :
    * P_n = P(X = n) = e^(-ρ) ρ^n / n!   [X ~ Poisson(ρ)]
  * **Figure**: `figures/fig6_predictive_distribution.png` — *Simulated M/M/1 balking queue at ρ=0.8 matches theoretical Poisson(0.8).*
* **Speaker Script**:
  > *"Recursive substitution from state 0 introduces factorials n! in the denominator. Normalizing ∑P_n = 1 gives P_0 = exp(-ρ) and P_n = exp(-ρ)ρ^n/n!, matching the Poisson(ρ) equilibrium confirmed on the right."*

---

### Slide 12: Meaning of Stationarity & Stability vs. Standard M/M/1
* **Section**: Stability Proof | **Time Window**: 8:15 - 9:00 | **Transition**: `wipe`
* **Visual Summary**:
  * **What Stationarity and Stability Mean**: Stationary: p_n(t) -> P_n settles to a time-invariant equilibrium with ∑ P_n = 1.   |   Stable: backlog never explodes (P_0 > 0, convergent sum, and finite mean queue size L = E[X] < ∞).
  * **Standard Patient M/M/1 (No Balking)**:
    * Effective arrival rate is constant λ_n = λ.
    * Normalization sum: P_0 ∑_{n=0}^∞ ρ^n (Geometric Series).
    * Ratio test: converges IF AND ONLY IF ρ < 1.
    * When ρ ≥ 1: sum diverges -> P_0 = 0, L = ρ/(1-ρ) -> ∞ (queue explodes!).
  * **M/M/1 Queue with Balking (b_n = 1/(n+1))**:
    * Effective arrival rate drops: λ_n = λ / (n+1).
    * Normalization sum: P_0 ∑_{n=0}^∞ ρ^n / n! = P_0 e^ρ (Exponential Series).
    * Ratio: λ_n / μ = ρ / (n+1) -> 0 as n -> ∞.
    * Radius of convergence R = ∞: finite for ALL ρ ∈ (0, ∞)!
* **Speaker Script**:
  > *"Let us clearly define stationarity and stability. Unlike a standard patient M/M/1 queue governed by a geometric series that diverges for ρ ≥ 1, balking creates an exponential series with infinite radius of convergence."*

---

### Slide 13: Formal Proof of Unconditional Stability (ρ < ∞)
* **Section**: Stability Proof | **Time Window**: 9:00 - 9:45 | **Transition**: `fade`
* **Visual Summary**:
  * **Three Sufficient Conditions Verified for Every ρ ∈ (0, ∞)**:
    * 1. Convergent Probability Mass: ∑_{n=0}^∞ P_n = e^(-ρ) ∑ ρ^n/n! = e^(-ρ) e^ρ = 1 < ∞. Also λ_n / μ = ρ / (n+1) -> 0 (< 1 whenever n > ρ - 1).
    * 2. Strictly Positive Idle Probability: P_0 = e^(-ρ) > 0 for every finite ρ (e.g., even at ρ = 10, P_0 ≈ 4.54 × 10^(-5) > 0), so the queue always empties repeatedly.
    * 3. Finite Mean Queue Length: L = E[X] = ∑_{n=1}^∞ n [e^(-ρ) ρ^n / n!] = ρ e^(-ρ) ∑_{n=1}^∞ ρ^(n-1)/(n-1)! = ρ < ∞.
  * **Physical Mechanism**:
    * Customer balking provides automatic negative congestion feedback: factorials n! outgrow any power ρ^n, preventing collapse under arbitrarily high nominal arrival overload λ >> μ.
* **Speaker Script**:
  > *"Here we prove all three stability criteria for every finite ρ: convergent unit probability mass, strictly positive empty probability P_0 > 0, and strictly finite mean occupancy L = ρ. Balking naturally caps congestion."*

---

### Slide 14: Discrete-Event Queue Simulation Methodology
* **Section**: Simulation & Code | **Time Window**: 9:45 - 10:30 | **Transition**: `push`
* **Visual Summary**:
  * **Next-Event Queue Simulator (queue_simulator.py)**:
    * Class: MM1BalkingDiscreteEventSimulator(lam, mu, seed).
    * 1. Initialize time t = 0, state X = 0, next_arrival ~ Exp(λ).
    * 2. Advance clock to min(next_arrival, next_departure).
    * 3. On Arrival: sample u ~ Uniform(0,1). Join iff u < 1/(X+1) -> X += 1, schedule departure ~ Exp(μ) if X == 1; else count arrival_balked.
    * 4. On Departure: X -= 1; schedule next departure if X > 0.
    * 5. Run 50,000 events and discard 5,000 warmup events.
  * **Two-Stage Simulation Design**:
    * Stage A — Physical Verification Simulator:
    * Validates empirically that continuous-time Exp(λ) arrivals + balking 1/(n+1) + Exp(μ) service reproduces P_n = Poisson(ρ) and empirical balking fraction.
    * Stage B — Stationary Monte Carlo Generator:
    * Calls sample_stationary_queue(ρ, n, 5000) to generate 5,000 independent replications of n well-spaced stationary snapshots for exact estimator MSE & 95% CI evaluation.
* **Speaker Script**:
  > *"Let us inspect our exact simulation architecture in src/queue_simulator.py. First, a continuous-time discrete-event simulator steps through 50,000 events after a 5,000-event warmup to verify physical dynamics. Second, sample_stationary_queue generates 5,000 Monte Carlo replications cleanly."*

---

### Slide 15: Code Snippet: Discrete-Event Simulation Loop
* **Section**: Simulation & Code | **Time Window**: 10:30 - 11:10 | **Transition**: `fade`
* **Visual Summary**:
  * **Code Snippet** (`src/queue_simulator.py -> MM1BalkingDiscreteEventSimulator.run_simulation()`):
```python
while event_count < max_events:
    if next_arrival < next_departure:
        current_time = next_arrival
        total_arrivals += 1
        join_prob = 1.0 / (current_state + 1.0)       # Joining rule b_n = 1 / (n + 1)
        if self.rng.random() < join_prob:
            current_state += 1
            events.append('arrival_joined')
            if current_state == 1:
                next_departure = current_time + self.rng.exponential(1.0 / self.mu)
        else:
            balked_arrivals += 1
            events.append('arrival_balked')
        next_arrival = current_time + self.rng.exponential(1.0 / self.lam)
    else:
        current_time = next_departure
        current_state -= 1
        events.append('departure')
        next_departure = (current_time + self.rng.exponential(1.0 / self.mu)
                          if current_state > 0 else float('inf'))
```
* **Speaker Script**:
  > *"This is the verbatim next-event loop from src/queue_simulator.py. Notice how join_prob = 1.0 / (current_state + 1.0) governs admission directly upon arrival, while next_departure is set to infinity whenever the server empties."*

---

### Slide 16: Data Generation & Statistical Sampling Bridge
* **Section**: Simulation & Code | **Time Window**: 11:10 - 11:50 | **Transition**: `fade`
* **Visual Summary**:
  * **Code Snippet** (`src/queue_simulator.py -> sample_stationary_queue()`):
```python
def sample_stationary_queue(rho: float, sample_size: int,
                            num_replications: int = 10000, seed: int = None):
    rng = np.random.default_rng(seed)
    return rng.poisson(lam=rho, size=(num_replications, sample_size))
```
  * **Sampling Assumption & Stress Data Generation**:
    * Statistical Bridge (Mid-Sem Sec. 6): continuous observations of X(t) are autocorrelated; discrete inference assumes snapshots x_1,...,x_n are taken at well-spaced steady-state epochs so X_i ~ i.i.d. Poisson(ρ).
    * Reproducibility: deterministic PCG64 RNG via np.random.default_rng(seed=42).
    * Sensor Noise Stress Data: X_tilde = X + Poisson(λ_noise) for λ_noise ∈ {0.1, 0.3, 0.5}.
    * Balking Perturbation Data: altered arrival intensity ρ_eff = ρ(1 - 0.2·δ) for δ ∈ {10%, 30%}, evaluated against true baseline ρ.
* **Speaker Script**:
  > *"Crucially matching Section 6 of our Mid-Sem Report, iid Poisson(ρ) sampling is a discrete statistical snapshot assumption at spaced epochs. Under stress testing, we inject additive Poisson sensor noise or balking probability shifts and evaluate estimators against true ρ."*

---

### Slide 17: Code Snippet: 10-Feature Engineering Pipeline
* **Section**: Simulation & Code | **Time Window**: 11:50 - 12:30 | **Transition**: `fade`
* **Visual Summary**:
  * **Code Snippet** (`src/queue_simulator.py -> extract_features_from_sequence(seq)`):
```python
def extract_features_from_sequence(seq: np.ndarray) -> np.ndarray:
    n = len(seq)
    mean_val, var_val, median_val = np.mean(seq), np.var(seq), np.median(seq)
    p0_proxy = np.mean(seq == 0)          # Empirical idle frequency P_0
    p_high_proxy = np.mean(seq >= 2)      # Congestion frequency P(X >= 2)
    max_val = np.max(seq)                 # Peak backlog
    if n > 1:
        diff_var = float(np.var(np.diff(seq)))
        s1, s2 = np.std(seq[:-1]), np.std(seq[1:])
        lag1_corr = (float(np.corrcoef(seq[:-1], seq[1:])[0, 1])
                     if s1 > 1e-5 and s2 > 1e-5 else 0.0)
        if np.isnan(lag1_corr): lag1_corr = 0.0
    else:
        diff_var, lag1_corr = 0.0, 0.0
    half = max(1, n // 2)
    return np.array([mean_val, var_val, mean_val - median_val, p0_proxy,
                     p_high_proxy, max_val, diff_var, lag1_corr,
                     np.mean(seq[:half]), np.mean(seq[half:])])
```
* **Speaker Script**:
  > *"Our feature extractor transforms any raw queue sequence into a 10-dimensional telemetry vector: sample mean, variance, skewness proxy (mean minus median), idle proportion, congestion proportion (>=2), max backlog, step-difference variance, lag-1 autocorrelation, and first/second half rolling means."*

---

### Slide 18: Experimental Benchmark Suite Overview (experiments.py)
* **Section**: Simulation & Code | **Time Window**: 12:30 - 13:15 | **Transition**: `push`
* **Visual Summary**:
  * **Data Table**: Experiment | Grid / Conditions | Replications | Metrics Recorded (4 rows)
  * **Summary Note**: Companion script src/appendix_simulation.py adds exact Bayesian CI bounds, Beta/InvBeta sweeps (0.5, 1, 2, 3, 5), and bootstrap ML CIs covering all 16 Paper Tables.
* **Speaker Script**:
  > *"All benchmarks run automatically via src/experiments.py and src/appendix_simulation.py across four experiments plus full Paper Table 1-16 replication."*

---

### Slide 19: ML Training Pipeline & Model Hyperparameters
* **Section**: Simulation & Code | **Time Window**: 13:15 - 14:00 | **Transition**: `fade`
* **Visual Summary**:
  * **Code Snippet** (`src/estimators.py -> get_ml_models()`):
```python
def get_ml_models():
  return {
    'Linear Regression': LinearRegression(),
    'Decision Tree': DecisionTreeRegressor(
        max_depth=5, random_state=42),
    'Random Forest': RandomForestRegressor(
        n_estimators=100, max_depth=6,
        random_state=42, n_jobs=-1),
    'Neural Network': MLPRegressor(
        hidden_layer_sizes=(64, 32, 16),
        activation='relu', alpha=0.01,
        learning_rate_init=0.005,
        max_iter=200, random_state=42)
  }
```
  * **Stratified Training Protocol (experiments.py)**:
    * Dataset: 2,000 sequences per (ρ, n) condition -> 30,000 sequences × 10 features.
    * Split: Stratified on ρ into 70% Train (21,000), 15% Val (4,500), 15% Held-out Test (4,500).
    * Scaling: StandardScaler fit strictly on X_train for LR & MLP; raw scale features for Decision Tree and Random Forest.
    * Blind Telemetry: Models never observe true λ or μ during inference.
* **Speaker Script**:
  > *"Here are the exact scikit-learn hyperparameters in get_ml_models(). All models train strictly on observable telemetry sequences split 70/15/15 stratified on ρ."*

---

### Slide 20: Classical MLE: Log-Likelihood, Optimality & CRLB (Ross, 2014)
* **Section**: Estimators & Code | **Time Window**: 14:00 - 14:40 | **Transition**: `wipe`
* **Visual Summary**:
  * **Log-Likelihood & Derivative Verification**:
    * For i.i.d. stationary snapshots x_1,...,x_n ~ Poisson(ρ) with y = ∑ x_i:
    * L(ρ | X) = e^(-nρ) ρ^y / ∏ x_i!   =>   ℓ(ρ) = -nρ + y ln ρ - ∑ ln(x_i!)
    * First derivative = 0:  ℓ'(ρ) = -n + y/ρ = 0   ==>   ρ_hat_MLE = y/n = x_bar.
    * Second derivative (concavity check): ℓ''(ρ) = -y / ρ^2 < 0 whenever y > 0 (unique global maximum!).
    * Boundary case y = 0: ℓ(ρ) = -nρ decreases strictly on ρ ≥ 0 => ρ_hat_MLE = 0.
  * **Statistical Properties & Failure Modes**:
    * • Strictly Unbiased: E[ρ_hat_MLE] = ρ.
    * • Achieves Cramér-Rao Lower Bound: Var(ρ_hat_MLE) = ρ / n.
    * • Small-Sample Under-Coverage: asymptotic Wald CI x_bar ± 1.96√(x_bar/n) drops to 86.0%-89.5% at n=10 and can dip negative (-0.049 at ρ=0.2).
    * • Noise Vulnerability: passes additive sensor bias directly into x_bar.
* **Speaker Script**:
  > *"As proved in our Mid-Sem report and Ross (2014), Classical MLE maximizes log-likelihood with negative second derivative -y/ρ^2 < 0 to give the sample mean x_bar. It attains the Cramér-Rao bound ρ/n, yet under-covers in small samples and breaks down under sensor noise."*

---

### Slide 21: Bayesian Inference: SELF vs. Precautionary Loss (PLF)
* **Section**: Estimators & Code | **Time Window**: 14:40 - 15:20 | **Transition**: `fade`
* **Visual Summary**:
  * **Bayes Updating Rule**: With prior density τ(ρ), posterior is g(ρ | x) = L(ρ | x) τ(ρ) / ∫_0^∞ L(ρ | x) τ(ρ) dρ.
  * **Squared Error Loss Function (SELF)**:
    * Symmetric quadratic penalty:  L(ρ_hat, ρ) = (ρ_hat - ρ)^2
    * Bayes estimator (minimizes posterior MSE):
    * ρ_hat_SELF = E[ρ | x]
    * Treats +0.2 over-provisioning and -0.2 under-provisioning equally.
  * **Precautionary Loss Function (Norstrom, 1996)**:
    * Asymmetric penalty:  L_PLF(ρ_hat, ρ) = (ρ_hat - ρ)^2 / ρ_hat
    * As ρ_hat -> 0, L_PLF -> ∞ (severely penalizes underestimation!).
    * Bayes estimator:  ρ_hat_PLF = √(E[ρ^2 | x])
    * By Jensen's inequality, ρ_hat_PLF ≥ ρ_hat_SELF always—guaranteeing a safety margin!
* **Speaker Script**:
  > *"In Bayesian estimation, SELF minimizes expected MSE via the posterior mean E[ρ|x]. Norstrom's Precautionary Loss divides by ρ_hat, heavily penalizing underestimation and yielding √E[ρ^2|x], which exceeds SELF by Jensen's inequality."*

---

### Slide 22: Conjugate Gamma Prior & Objective Jeffreys Prior
* **Section**: Estimators & Code | **Time Window**: 15:20 - 16:00 | **Transition**: `fade`
* **Visual Summary**:
  * **1. Conjugate Gamma Prior: Gamma(a, b)**:
    * τ_G(ρ) = [b^a / Γ(a)] ρ^(a-1) e^(-bρ),   a, b > 0.
    * Conjugacy yields exact posterior:  ρ | x ~ Gamma(a + y, b + n).
    * ρ_hat_SELF = (a + y) / (b + n)
    * ρ_hat_PLF  = √[(a + y)(a + y + 1)] / (b + n)
    * • Analytic 0.3 ms updates + exact Gamma quantile 95% credible intervals.
    * • Tested configs: (1,1), (0.4,1), (0.4,0.4), (1,0.4).
  * **2. Objective Jeffreys Prior: τ_J(ρ) ∝ ρ^(-1/2)**:
    * Derived from Fisher Information I(ρ) = n/ρ:  τ_J(ρ) ∝ √I(ρ) ∝ ρ^(-1/2).
    * Produces exact Gamma(y + 0.5, n) posterior with ZERO tunable parameters:
    * ρ_hat_SELF = (y + 0.5) / n
    * ρ_hat_PLF  = √[(y + 0.5)(y + 1.5)] / n
    * • Reparameterization-invariant objective baseline.
    * • Raises n=10 coverage from MLE's 86-89.5% to 93.1-98.5%.
* **Speaker Script**:
  > *"Conjugate Gamma and Jeffreys priors both yield closed-form Gamma posteriors in sub-millisecond time. Gamma allows informative domain shrinkage, while Jeffreys requires zero tuning hyperparameters."*

---

### Slide 23: 3. Inverted Beta Prior & Numerical Quadrature
* **Section**: Estimators & Code | **Time Window**: 16:00 - 16:40 | **Transition**: `fade`
* **Visual Summary**:
  * **Heavy-Tailed Inverted Beta Density**:
    * τ_B(ρ) = [1 / B(a, b)] · ρ^(a-1) / (1 + ρ)^(a+b),   ρ > 0.
    * Posterior kernel:  g(ρ | x) ∝ ρ^(a+y-1) (1 + ρ)^(-(a+b)) e^(-nρ).
    * Analytical ratio via Tricomi confluent hypergeometric U(a,b,z):
    * ρ_hat_SELF = [(a+y) U(a+b, b-y, n)] / [n U(a+b, b-y+1, n)].
  * **Peak-Centered Quadrature Stability**:
    * For large sums y, direct ρ^y evaluation overflows IEEE-754 floating-point.
    * Our implementation shifts the log-kernel by its value at the posterior mode ρ_0 = max(0.01, (a+y-1)/(n+0.1)):
    * kernel(ρ) = exp(log_k(ρ) - log_k(ρ_0))
    * Evaluated via scipy.integrate.quad on [0, ∞), achieving strongest small-sample MSE shrinkage (0.0370 at ρ=0.5, n=10) at ~1.9 s batch runtime.
* **Speaker Script**:
  > *"The non-conjugate Inverted Beta prior imposes polynomial tail regularization. To prevent numerical overflow in ρ^y during quadrature, we center the log-posterior kernel at its approximate mode before calling scipy.integrate.quad."*

---

### Slide 24: Code Snippet: Classical & Bayesian Estimators
* **Section**: Estimators & Code | **Time Window**: 16:40 - 17:20 | **Transition**: `fade`
* **Visual Summary**:
  * **Code Snippet** (`src/estimators.py -> bayes_gamma() and peak-centered bayes_inverted_beta()`):
```python
def bayes_gamma(samples, a=1.0, b=1.0, loss='SELF'):
    n, y = samples.shape[-1], np.sum(samples, axis=-1)
    est = (a + y) / (b + n) if loss == 'SELF' else np.sqrt((a + y) * (a + y + 1.0)) / (b + n)
    return est, stats.gamma.ppf(0.025, a=a+y, scale=1/(b+n)), stats.gamma.ppf(0.975, a=a+y, scale=1/(b+n))

def bayes_inverted_beta(samples, a=2.0, b=2.0, loss='SELF'):
    n, y_vals = samples.shape[-1], np.atleast_1d(np.sum(samples, axis=-1))
    for i, y in enumerate(y_vals):
        rho0 = max(0.01, (a + y - 1.0) / (n + 0.1))
        log_k = lambda r: -1e10 if r <= 0 else (a+y-1)*np.log(r) - (a+b)*np.log1p(r) - n*r
        log_k0 = log_k(rho0)
        kern = lambda r: np.exp(log_k(r) - log_k0)
        denom, _ = integrate.quad(kern, 0, np.inf, limit=200)
        e_rho  = integrate.quad(lambda r: r * kern(r), 0, np.inf, limit=200)[0] / denom
        e_rho2 = integrate.quad(lambda r: (r**2) * kern(r), 0, np.inf, limit=200)[0] / denom
```
* **Speaker Script**:
  > *"This code from src/estimators.py implements exact closed-form Gamma updates and overflow-safe peak-centered quadrature for Inverted Beta under both SELF and PLF."*

---

### Slide 25: Machine Learning Formulations & Multi-Feature Advantage
* **Section**: Estimators & Code | **Time Window**: 17:20 - 18:00 | **Transition**: `fade`
* **Visual Summary**:
  * **Four Supervised ML Regressors**:
    * Linear Regression: ordinary least squares over standardized 10-feature vector.
    * Decision Tree (max_depth=5): orthogonal region splitting across queue statistics.
    * Random Forest (100 trees, depth=6): bootstrap-aggregated tree ensemble reducing variance.
    * Neural Network (MLP 64-32-16): ReLU layers with L2 weight decay α = 0.01.
  * **How ML Outperforms MLE on Total MSE**:
    * • The Cramér-Rao theorem binds ONLY strictly unbiased estimators on single i.i.d. variates.
    * • Tree ensembles and MLPs operate on 10 sequential telemetry features (variance, P_0, skewness, autocorrelation, rolling means).
    * • Regularized non-linear shrinkage trades negligible bias for dramatic variance reduction—and isolates additive sensor noise!
* **Speaker Script**:
  > *"Committee members often ask how ML beats MLE when MLE achieves the Cramér-Rao bound. The answer is precise: CRLB restricts unbiased single-moment estimators, whereas ML combines 10 sequence telemetry features with regularized bias-variance shrinkage."*

---

### Slide 26: Result 1: Classical MLE O(1/n) MSE Convergence
* **Section**: Classical & Bayes Results | **Time Window**: 18:00 - 18:35 | **Transition**: `wipe`
* **Visual Summary**:
  * **Exact Theoretical O(1/n) Variance Match**:
    * Theoretical law:  MSE(MLE) = Var(x_bar) = ρ / n.
    * • ρ = 0.2:  0.0199 (n=10)  ->  0.0010 (n=200).
    * • ρ = 0.5:  0.0494 (n=10)  ->  0.0025 (n=200).
    * • ρ = 0.8:  0.0810 (n=10)  ->  0.0040 (n=200).
    * Heavy traffic (ρ=0.8) carries 4× the MSE of ρ=0.2, matching Poisson dispersion Var(X) = ρ.
  * **Figure**: `figures/fig1_mle_convergence.png` — *Empirical MSE of MLE scales inversely with sample size n across all ρ.*
* **Speaker Script**:
  > *"Turning to empirical results: MLE MSE follows exact 1/n decay matching theoretical variance ρ/n across all 5 sample sizes and 3 traffic intensities."*

---

### Slide 27: Paper Table 1 vs. Simulation: Classical MLE (All 15 Cells)
* **Section**: Classical & Bayes Results | **Time Window**: 18:35 - 19:15 | **Transition**: `fade`
* **Visual Summary**:
  * **Data Table**: ρ | n | Paper Est. | Sim. Est. | Paper MSE | Sim. MSE | MSE Rel. Error (6 rows)
  * **Summary Note**: Relative MSE deviations stay strictly below 5% (-4.25% to +1.25%) across all 15 configurations, converging to exact 0.00% agreement at n=200.
* **Speaker Script**:
  > *"Contrasting directly against Paper Table 1 (Ammar et al., 2025), our 5,000-replication Monte Carlo MSE agrees within 5% across all 15 conditions and reaches exact 0.00% deviation by n=200."*

---

### Slide 28: Result 2: Bayesian Loss Functions (SELF vs. PLF at ρ = 0.2)
* **Section**: Classical & Bayes Results | **Time Window**: 19:15 - 19:50 | **Transition**: `fade`
* **Visual Summary**:
  * **Figure**: `figures/fig2_bayesian_loss_functions.png`
  * **Takeaway**: Gamma(1,1) SELF vs. PLF at ρ=0.2: SELF gives lower MSE (0.0216 vs. 0.0297 at n=10), while PLF injects precautionary positive bias (+0.1136 vs. +0.0721) to prevent underestimation.
* **Speaker Script**:
  > *"Comparing SELF vs. PLF under Gamma(1,1) at ρ=0.2: SELF minimizes MSE at every n, while PLF systematically adds positive bias when sample uncertainty is high (n=10) and tapers smoothly as n reaches 200."*

---

### Slide 29: Why Three Priors & Two Loss Functions? Graphical Contrast
* **Section**: Classical & Bayes Results | **Time Window**: 19:50 - 20:30 | **Transition**: `fade`
* **Visual Summary**:
  * **Figure**: `figures/fig10_priors_loss_comparison.png`
  * **Takeaway**: Distinct Roles at n=10: Jeffreys = objective zero-hyperparameter coverage (93-99%); Gamma(0.4,1) = analytic 0.3 ms shrinkage (-17% MSE); InvBeta(2,2) = maximum small-n shrinkage (0.0370 vs. 0.0494 MLE); SELF vs. PLF = accuracy vs. conservative bias.
* **Speaker Script**:
  > *"This graphical contrast answers why we benchmarked three prior families and two losses. Each prior solves a distinct practical constraint: Jeffreys needs zero parameters, Gamma gives instant conjugacy, and Inverted Beta maximizes variance reduction."*

---

### Slide 30: Small-Sample Priors & Loss Summary Table (n = 10, ρ = 0.5)
* **Section**: Classical & Bayes Results | **Time Window**: 20:30 - 21:05 | **Transition**: `fade`
* **Visual Summary**:
  * **Data Table**: Estimator / Prior | MSE (SELF) | MSE (PLF) | Bias (SELF) | Bias (PLF) | 95% Cov. | Primary Operational Strength (6 rows)
  * **Summary Note**: Informative Gamma(0.4,1) and heavy-tailed InvBeta(2,2) cut small-sample MSE by 17%-25% relative to MLE while maintaining 94.7%-98.0% interval coverage.
* **Speaker Script**:
  > *"Numerically at ρ=0.5, n=10: Classical MLE under-covers at 87.3% with MSE 0.0494, whereas InvBeta(2,2) drops MSE by 25% to 0.0370 with 96.4% coverage, and PLF adds +0.038 to +0.102 protective bias."*

---

### Slide 31: Comprehensive Benchmark: 95% Interval Coverage & Bias
* **Section**: Classical & Bayes Results | **Time Window**: 21:05 - 21:40 | **Transition**: `fade`
* **Visual Summary**:
  * **Figure**: `figures/fig11_ci_coverage_and_bias.png`
  * **Takeaway**: At n=10, Classical MLE's Wald CI drops to 86.0%-89.5% coverage due to Poisson skewness & zero-inflation, while Bayesian credible intervals hold >= 93.1% and prior bias vanishes as O(1/n).
* **Speaker Script**:
  > *"Here we address Objective 3 directly: MLE confidence intervals suffer substantial under-coverage at n=10 due to discrete Poisson skew, while Bayesian intervals achieve nominal >=93.1% coverage cleanly."*

---

### Slide 32: MSE, Bias, Width & Coverage Table (5,000 MC Reps)
* **Section**: Classical & Bayes Results | **Time Window**: 21:40 - 22:15 | **Transition**: `fade`
* **Visual Summary**:
  * **Data Table**: ρ | Estimator (Loss) | MSE (n=10) | Bias (n=10) | 95% Cov. (n=10) | Width (n=10) | MSE (n=200) | 95% Cov. (n=200) (11 rows)
  * **Summary Note**: By n=200, Bayesian prior bias shrinks below 0.004 and MSE converges with MLE while keeping tight, calibrated ~95% credible bounds.
* **Speaker Script**:
  > *"Across all 3 ρ values, notice how once ρ >= 0.5 Bayesian intervals achieve BOTH higher coverage (94-98% vs. 87-89%) AND narrower widths (0.8320 for InvBeta vs. 0.8552 for MLE)!"*

---

### Slide 33: Result 3: ML vs. Classical & Bayesian MSE Comparison
* **Section**: ML & Robustness | **Time Window**: 22:15 - 22:55 | **Transition**: `wipe`
* **Visual Summary**:
  * **Figure**: `figures/fig3_ml_model_comparison.png`
  * **Takeaway**: n=10: Neural Net (0.0242) & Random Forest (0.0253) cut MLE (0.0478) error ~50% at ρ=0.5; DT (0.0275) & RF (0.0282) cut MLE (0.0920) by >3× at ρ=0.8.  n=200: RF reaches 0.55×10^-3 vs. MLE 2.75×10^-3 (5× improvement).
* **Speaker Script**:
  > *"Operating strictly on observable sequence features, ML regressors deliver massive gains: cutting MLE MSE roughly in half at n=10, ρ=0.5, over 3-fold at ρ=0.8, and reaching 0.55 × 10^-3 at n=200!"*

---

### Slide 34: ML Sample Size Scaling & Feature Importance
* **Section**: ML & Robustness | **Time Window**: 22:55 - 23:30 | **Transition**: `fade`
* **Visual Summary**:
  * **Left Figure**: `figures/fig4_sample_size_scaling_ml.png` — ML MSE decreases cleanly across n = 10 -> 200.
  * **Right Figure**: `figures/fig5_feature_importance.png` — RF assigns 97.6% importance to Mean Queue Length + 2.4% higher-order features (skewness 0.9%, lag-1 autocorr 0.4%, max 0.3%, diff var 0.2%).
* **Speaker Script**:
  > *"Feature importance decomposition explains why ML improves on simple sample averaging: Mean Queue Length provides the 97.6% anchor, while higher-order skewness, autocorrelation, and max backlog perform fine non-linear shrinkage."*

---

### Slide 35: Posterior Predictive Distribution Validation (ρ = 0.8)
* **Section**: ML & Robustness | **Time Window**: 23:30 - 24:05 | **Transition**: `fade`
* **Visual Summary**:
  * **Queue Occupancy Reconstruction**:
    * Comparing empirical simulated queue histogram (ρ = 0.8) against predictive Poisson distribution parameterized by ML estimate ρ_hat_ML:
    * • Empty-system probability P_0 = e^(-0.8) ≈ 0.449 matches seamlessly.
    * • High-backlog tail probabilities (X ≥ 3) track closely without systematic skew.
    * • Confirms end-to-end fidelity of feature-based inference.
  * **Figure**: `figures/fig6_predictive_distribution.png` — *Overlay of simulated occupancy vs. predicted Poisson(ρ_hat_ML) distribution.*
* **Speaker Script**:
  > *"Even without knowing λ or μ, feeding the ML predicted ρ_hat back into the analytical Poisson distribution reproduces the exact simulated empirical queue occupancy profile."*

---

### Slide 36: Result 4: Stress Testing under Noise & Balking Shifts
* **Section**: ML & Robustness | **Time Window**: 24:05 - 24:45 | **Transition**: `fade`
* **Visual Summary**:
  * **Figure**: `figures/fig7_robustness_analysis.png`
  * **Takeaway**: Under Poisson sensor noise λ_noise=0.5 (ρ=0.5, n=100), MLE & Bayes SELF surge to MSE ≈ 0.2570 (+5,070%), whereas Neural Net (0.0839) & Random Forest (0.0859) slash error by 67.4%. Under 30% balking shift, RF MSE = 0.0019 vs. MLE 0.0056.
* **Speaker Script**:
  > *"In stress tests, Classical MLE and Bayesian SELF collapse under additive Poisson sensor noise (MSE jumps to 0.2570), while Neural Networks and Random Forests retain MSE ~0.084—cutting error by 67.4%."*

---

### Slide 37: Mathematical Proof: Why Classical MLE Surges +5,070% Under Noise
* **Section**: ML & Robustness | **Time Window**: 24:45 - 25:30 | **Transition**: `fade`
* **Visual Summary**:
  * **Exact MSE Bias-Variance Decomposition (ρ=0.5, n=100)**:
    * Clean baseline: MSE_clean = ρ/n = 0.5/100 = 0.005000 (Simulated: 0.004971).
    * Inject independent sensor noise ε_i ~ Poisson(0.5):
    * X_tilde = X_i + ε_i  =>  E[ρ_hat_MLE] = 0.5 + 0.5 = 1.0.
    * Systematic Bias = +0.5  =>  Bias^2 = (0.5)^2 = 0.2500.
    * Variance = (0.5 + 0.5)/100 = 0.0100.
    * Predicted MSE = Bias^2 + Var = 0.2500 + 0.0100 = 0.2600!
  * **Simulated Verification & ML Defense**:
    * Observed clean MSE: 0.004971 (reported 0.0050).
    * Observed noisy MSE: 0.257011 (reported 0.2570).
    * Exact surge = (0.257011 - 0.004971) / 0.004971 = +5,070% (51.7×).
    * Why ML resists: noise alters variance, P_0, and step-difference variance asymmetrically relative to mean inflation, enabling partial denoising!
* **Speaker Script**:
  > *"This slide gives the complete mathematical proof answering whether the +5,070% MSE jump is justifiable: Bias^2 alone is 0.25 plus variance 0.01 = 0.260 theoretically, matching our simulated 0.257011 (up from 0.004971) to three significant figures!"*

---

### Slide 38: Paper Table 11 Validation with 95% CIs (ρ = 0.5)
* **Section**: ML & Robustness | **Time Window**: 25:30 - 26:10 | **Transition**: `fade`
* **Visual Summary**:
  * **Figure**: `figures/fig9_paper_vs_simulation.png`
  * **Data Table**: Model (n=10, ρ=0.5) | Paper MSE [95% CI] | Sim. MSE [95% CI] (6 rows)
  * **Summary Note**: Both Ammar et al. (2025) and our pipeline consistently rank Neural Net & Random Forest strictly ahead of MLE and Bayes across clean & noisy tests.
* **Speaker Script**:
  > *"Contrasting Paper Table 11 alongside 95% bootstrap confidence intervals confirms full qualitative alignment: ML regressors lead every classical baseline."*

---

### Slide 39: Result 5: Computational Runtime Latency (1,000-Batch)
* **Section**: ML & Robustness | **Time Window**: 26:10 - 26:45 | **Transition**: `fade`
* **Visual Summary**:
  * **Wall-Clock Latency Benchmark (n = 200)**:
    * • Linear Reg / Decision Tree: 0.008 - 0.009 ms
    * • Classical MLE: 0.019 ms
    * • Neural Network Inference: 0.051 ms
    * • Analytic Bayes Gamma: 0.29 ms
    * • Random Forest (100 trees): 0.536 ms
    * • Bayes Inverted Beta (Quad): 1.911 seconds
    * Pre-trained ML inference executes >3,500× faster than non-conjugate Bayesian quadrature!
  * **Figure**: `figures/fig8_computational_efficiency.png` — *Runtime scaling across n ∈ {50, 100, 200} batches of 1,000 predictions.*
* **Speaker Script**:
  > *"In real-time telemetry, latency matters. Classical MLE, analytic Gamma Bayes, and pre-trained ML execute in sub-millisecond time, whereas non-conjugate Inverted Beta quadrature requires nearly 2 seconds per batch."*

---

### Slide 40: Appendix Synthesis: Paper Tables 1-9 (Classical & Bayesian)
* **Section**: Synthesis & Q&A | **Time Window**: 26:45 - 27:25 | **Transition**: `wipe`
* **Visual Summary**:
  * **Figure**: `figures/fig12_appendix_bayesian_comparison.png`
  * **Takeaway**: Tables A.1-A.9 vs. Paper: Jeffreys matches almost identically (0.2493 vs. 0.2495 SELF; 0.2937 vs. 0.2939 PLF at n=10); Gamma & InvBeta match MSE=0.0010 by n=200, and Bayesian 95% CrIs stay >0 while MLE Wald dips negative (-0.049) at n=10, ρ=0.2.
* **Speaker Script**:
  > *"Appendix Tables A.1 through A.9 verify every Bayesian benchmark in Ammar et al. (2025) complete with 95% credible intervals. Notice Jeffreys replicates the paper down to the 4th decimal place."*

---

### Slide 41: Appendix Synthesis: Paper Tables 10-16 (ML, Stress & Speed)
* **Section**: Synthesis & Q&A | **Time Window**: 27:25 - 28:00 | **Transition**: `fade`
* **Visual Summary**:
  * **Figure**: `figures/fig13_appendix_ml_robustness_runtime.png`
  * **Takeaway**: Tables A.10-A.16 replicate pooled MSE, per-(n,ρ) breakdowns, feature ranking, noise/balking trajectories, and speed hierarchy. Complete provenance mapping is documented in TABLE_GENERATION_GUIDE.md.
* **Speaker Script**:
  > *"Appendix Tables A.10-A.16 confirm every ML, stress-test, and runtime table in the paper, with exact script-to-table provenance recorded in TABLE_GENERATION_GUIDE.md."*

---

### Slide 42: Operational Decision Matrix: Accuracy vs. Interpretability
* **Section**: Synthesis & Q&A | **Time Window**: 28:00 - 28:35 | **Transition**: `push`
* **Visual Summary**:
  * **Data Table**: Criterion | Classical MLE | Bayes (SELF) | Bayes (PLF) | ML (RF / MLP) (7 rows)
  * **Summary Note**: Decision Rule: MLE for clean embedded edge; Bayesian PLF where under-provisioning is dangerous; RF/MLP for noisy sensor telemetry.
* **Speaker Script**:
  > *"This decision matrix synthesizes our entire study for system architects: pick MLE for clean large samples, Bayesian PLF when underestimating congestion carries severe clinical or SLA penalties, and RF/MLP for noisy streams."*

---

### Slide 43: Conclusions & Verification of All Four Project Objectives
* **Section**: Synthesis & Q&A | **Time Window**: 28:35 - 29:05 | **Transition**: `fade`
* **Visual Summary**:
  * **Objectives 1 & 2 Achieved**:
    * 1. Mathematical Formulation & Stability: derived X ~ Poisson(ρ) via flow balance and proved stability for all ρ < ∞ (Ross, 2014; Gross et al., 2008).
    * 2. Multi-Paradigm Estimators: implemented MLE (ℓ''<0), closed-form Gamma & Jeffreys, peak-centered InvBeta quadrature (SELF & PLF), and LR/DT/RF/MLP.
  * **Objectives 3 & 4 Achieved**:
    * 3. Empirical Monte Carlo Benchmarks: verified MSE, bias, ≥93.1% Bayes coverage vs. 86-89.5% MLE coverage at n=10, -67.4% noisy ML advantage, runtime, and Paper Tables 1-16.
    * 4. Operational Framework: quantified accuracy, uncertainty calibration, and runtime trade-offs.
* **Speaker Script**:
  > *"Every objective laid out in Section 1.2 is fully achieved and cross-checked mathematically, programmatically, and visually against Ammar et al. (2025)."*

---

### Slide 44: Future Work & Research Extensions
* **Section**: Synthesis & Q&A | **Time Window**: 29:05 - 29:35 | **Transition**: `fade`
* **Visual Summary**:
  * **Queueing Theory Extensions**:
    * Customer Reneging (M/M/1+M): already-queued customers abandon after Exp(θ) patience, changing backward rates to μ + (n-1)θ (n ≥ 1) and shifting away from pure Poisson.
    * Multi-Server Impatient Queues (M/M/c): extending ρ = λ/(cμ) estimation to parallel hospital/cloud servers.
    * Non-Markovian Systems (M/G/1, GI/G/1): settings without closed likelihoods where sequence ML thrives.
  * **Algorithmic & Applied Extensions**:
    * Time-Varying Arrival Rates λ(t): sliding-window Bayesian updating & Kalman filtering for bursty diurnal traffic.
    * Hybrid Bayesian Neural Networks (BNNs): uniting ML noise resilience with calibrated posterior/conformal intervals.
    * Real Telemetry Benchmarks: validation on anonymized hospital ED triage logs and cloud API gateways.
* **Speaker Script**:
  > *"Looking forward, incorporating customer reneging—abandonment after joining—along with multi-server M/M/c queues, time-varying traffic, and Hybrid Bayesian Neural Networks represents an exciting path ahead."*

---

### Slide 45: Committee Q&A Quick-Reference Summary
* **Section**: Defense Q&A | **Time Window**: 29:35 - 30:00 | **Transition**: `fade`
* **Visual Summary**:
  * **Anticipated Committee Questions (Slide References Ready)**:
    * Q1 (Poisson vs. Geometric): joining rule b_n = 1/(n+1) throttles births to λ/(n+1), multiplying to ρ^n/n! and normalizing to e^(-ρ) ρ^n / n! (Slides 10-13).
    * Q2 (Why ML beats MLE despite CRLB): CRLB bounds unbiased i.i.d. point estimators; ML applies regularized shrinkage over 10 sequential telemetry features (Slides 17, 25, 34).
    * Q3 (Why +5,070% MLE surge under noise): E[x_bar_noisy] = 0.5 + 0.5 = 1.0 => Bias^2 = 0.25 + Var 0.01 = 0.260 vs. 0.0050 clean (Slide 37).
    * Q4 (Why 3 priors & 2 losses): Jeffreys (0-param ≥93% cov), Gamma (0.3 ms analytic), InvBeta (0.0370 min MSE); SELF (MSE) vs. PLF (safety margin) (Slides 21, 29, 30).
  * **Thank You! Questions & Discussion Welcome**:
    * Sachin Kumar Sah (2023UMA0234)  |  Nishchay Chaudhary (2023UMA0226)  |  Supervisor: Dr. Nitin — Dept. of Mathematics & Computing, IIT Jammu.
* **Speaker Script**:
  > *"Thank you very much, Dr. Nitin and respected committee members. We have this quick-reference Q&A summary slide ready and welcome your questions."*

---

## Anticipated Committee Q&A Reference Bank

1. **Q1: How did the forward balance equations arise, and why use Poisson instead of Geometric?** (Ref: Slides 10–13)  
   * *Answer*: Balancing probability flow into minus out of state $n$ gives $dp_n(t)/dt$ (Gross et al., 2008). Setting $dp_n/dt=0$ at stationarity yields $\lambda_n P_n = \mu P_{n+1}$. Unlike a standard patient $M/M/1$ queue ($\lambda_n = \lambda$, giving geometric $P_0 \rho^n$ needing $\rho < 1$), joining probability $b_n = 1/(n+1)$ throttles births to $\lambda/(n+1)$, producing $P_n = P_0 \rho^n/n!$ and normalizing cleanly via $\sum \rho^n/n! = e^\rho$ to $X \sim \text{Poisson}(\rho)$ for every finite $\rho < \infty$.

2. **Q2: Why did ML regressors achieve lower MSE than Classical MLE when MLE achieves the Cramér–Rao Lower Bound?** (Ref: Slides 17, 25, 34)  
   * *Answer*: The CRLB restricts *unbiased* estimators acting on a single sample distribution. In our telemetry pipeline, ML models inspect a 10-dimensional feature vector (including $P_0$, skewness proxy, lag-1 autocorrelation, max backlog, and jump variance) and trade negligible bias for large variance reduction via regularized shrinkage.

3. **Q3: Is the $+5{,}070\%$ Classical MLE MSE jump under Poisson noise ($\lambda_{\text{noise}}=0.5$) justifiable?** (Ref: Slide 37)  
   * *Answer*: Yes—mathematically exact. At $\rho=0.5, n=100$, baseline MLE MSE is $0.004971$ ($\approx \rho/n = 0.0050$). Adding independent $\text{Poisson}(0.5)$ noise inflates the sample mean to $\mathbb{E}[\hat{\rho}_{\text{MLE}}] = 0.5+0.5 = 1.0$, creating squared bias $(0.5)^2 = 0.250$ plus variance $1.0/100 = 0.010$ ($\text{MSE}_{\text{theory}} = 0.260$), closely matching our simulated $0.257011$ ($+5{,}070\%$, or $51.7\times$).

4. **Q4: Why benchmark three Bayesian priors and two loss functions?** (Ref: Slides 21–24, 29–30)  
   * *Answer*: At $n=10$, Jeffreys provides objective $0$-hyperparameter $93.1\%\text{--}98.5\%$ CrI coverage; Gamma gives $0.3\text{ ms}$ analytic speed with tuned shrinkage; Inverted Beta minimizes small-$n$ MSE ($0.0370$ vs. $0.0494$ MLE at $\rho=0.5$) via polynomial regularization. Symmetric SELF targets pure MSE ($\mathbb{E}[\rho|x]$), whereas Norstrom's PLF ($\sqrt{\mathbb{E}[\rho^2|x]}$) adds a deliberate positive margin against under-provisioning.
