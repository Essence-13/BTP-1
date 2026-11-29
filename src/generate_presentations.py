"""
Generates both:
1. Animated Editable PowerPoint Deck: presentation/BTP_Final_Defense.pptx
   - OOXML slide transitions (<p:transition>) & click-step entrance animations (<p:timing>)
   - Embedded high-res charts, native tables, styled code panels & full speaker notes
2. Interactive Animated HTML5 Presentation: presentation/slides.html
   - Smooth CSS3 transitions, click/arrow-key fragment animations, syntax highlighting,
     45-slide overview grid ('O'), presenter speaker notes & timer ('S'), fullscreen ('F')
"""

import os
import html as html_lib
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PRES_DIR = os.path.join(ROOT, 'presentation')
FIG_DIR = os.path.join(ROOT, 'figures')
os.makedirs(PRES_DIR, exist_ok=True)

# Palette
C_NAVY = RGBColor(20, 45, 95)
C_DARK = RGBColor(30, 41, 59)
C_TEAL = RGBColor(13, 148, 136)
C_BG = RGBColor(248, 250, 252)
C_CARD = RGBColor(255, 255, 255)
C_CARD_BLUE = RGBColor(239, 245, 255)
C_CARD_TEAL = RGBColor(236, 253, 249)
C_CODE_BG = RGBColor(15, 23, 42)
C_CODE_FG = RGBColor(226, 232, 240)
C_BORDER = RGBColor(203, 213, 225)
C_WHITE = RGBColor(255, 255, 255)
C_MUTED = RGBColor(100, 116, 139)
C_RED = RGBColor(185, 28, 28)

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"


def add_ooxml_transition_and_animations(slide, trans_kind: str, anim_shape_ids: list):
    """Attach valid OOXML <p:transition> and <p:timing> click entrance animations."""
    sld = slide._element
    # Remove any prior transition/timing
    for tag in (f"{{{P_NS}}}transition", f"{{{P_NS}}}timing"):
        old = sld.find(tag)
        if old is not None:
            sld.remove(old)

    # Transition element
    t_map = {
        "fade": '<p:fade/>',
        "push": '<p:push dir="l"/>',
        "wipe": '<p:wipe dir="r"/>',
        "cover": '<p:cover dir="l"/>',
    }
    inner_t = t_map.get(trans_kind, '<p:fade/>')
    trans_xml = f'<p:transition xmlns:p="{P_NS}" spd="med">{inner_t}</p:transition>'
    trans_el = etree.fromstring(trans_xml)

    # Timing element (sequential click-to-reveal fade on animated shapes)
    timing_el = None
    if anim_shape_ids:
        ctn_id = 3
        click_pars = []
        build_entries = []
        for idx, spid in enumerate(anim_shape_ids):
            p_outer = ctn_id
            p_inner = ctn_id + 1
            p_eff = ctn_id + 2
            s_id = ctn_id + 3
            f_id = ctn_id + 4
            ctn_id += 5
            click_pars.append(f"""
            <p:par>
              <p:cTn id="{p_outer}" fill="hold">
                <p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>
                <p:childTnLst>
                  <p:par>
                    <p:cTn id="{p_inner}" fill="hold">
                      <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                      <p:childTnLst>
                        <p:par>
                          <p:cTn id="{p_eff}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="clickEffect">
                            <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                            <p:childTnLst>
                              <p:set>
                                <p:cBhvr>
                                  <p:cTn id="{s_id}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>
                                  <p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>
                                  <p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>
                                </p:cBhvr>
                                <p:to><p:strVal val="visible"/></p:to>
                              </p:set>
                              <p:animEffect transition="in" filter="fade">
                                <p:cBhvr>
                                  <p:cTn id="{f_id}" dur="400"/>
                                  <p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>
                                </p:cBhvr>
                              </p:animEffect>
                            </p:childTnLst>
                          </p:cTn>
                        </p:par>
                      </p:childTnLst>
                    </p:cTn>
                  </p:par>
                </p:childTnLst>
              </p:cTn>
            </p:par>""")
            build_entries.append(f'<p:bldP spid="{spid}" grpId="0"/>')

        timing_xml = f"""
        <p:timing xmlns:p="{P_NS}">
          <p:tnLst>
            <p:par>
              <p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">
                <p:childTnLst>
                  <p:seq concurrent="1" nextAc="seek">
                    <p:cTn id="2" dur="indefinite" nodeType="mainSeq">
                      <p:childTnLst>{''.join(click_pars)}</p:childTnLst>
                    </p:cTn>
                    <p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>
                    <p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>
                  </p:seq>
                </p:childTnLst>
              </p:cTn>
            </p:par>
          </p:tnLst>
          <p:bldLst>{''.join(build_entries)}</p:bldLst>
        </p:timing>"""
        timing_el = etree.fromstring(timing_xml)

    # Insert before extLst if present, else append after cSld / clrMapOvr
    ext = sld.find(f"{{{P_NS}}}extLst")
    if ext is not None:
        idx = list(sld).index(ext)
        sld.insert(idx, trans_el)
        if timing_el is not None:
            sld.insert(idx + 1, timing_el)
    else:
        sld.append(trans_el)
        if timing_el is not None:
            sld.append(timing_el)


# ==============================================================================
# 45-SLIDE STRUCTURED CONTENT DEFINITION
# Each slide dict contains:
#   title, section, time, layout, transition, blocks/columns/table/figure/code, notes
# ==============================================================================
SLIDES = [
    # 1
    {
        "title": "Traffic Intensity Estimation in Impatient M/M/1 Queues",
        "subtitle": "Benchmarking Classical MLE, Bayesian Priors, and Machine Learning under Customer Balking",
        "section": "Title & Overview",
        "time": "0:00 - 0:45",
        "transition": "fade",
        "layout": "title_slide",
        "meta": [
            "B.Tech. Project Final Defense — Semester 7, Academic Year 2026-27",
            "Team: Sachin Kumar Sah (2023UMA0234)  |  Nishchay Chaudhary (2023UMA0226)",
            "Supervisor: Dr. Nitin",
            "Department of Mathematics and Computing  |  Indian Institute of Technology, Jammu",
            "Core Paper: Ammar, Das, & Al Harbi (Applied Soft Computing, 2025)   |   Books: Ross (2014), Gross et al. (2008)",
            "November 2026"
        ],
        "notes": "Good afternoon, respected committee members and Dr. Nitin. Welcome to our B.Tech. Project final defense from the Department of Mathematics and Computing, IIT Jammu. Over the next 30 minutes, we present the complete stochastic theory, simulation code, Monte Carlo evaluation, paper validation, and operational takeaways for traffic intensity estimation in M/M/1 queues with customer balking."
    },
    # 2
    {
        "title": "Presentation Roadmap (30-Minute Defense)",
        "section": "Overview",
        "time": "0:45 - 1:30",
        "transition": "push",
        "layout": "two_cards",
        "cards": [
            ("Part I: Theory & Simulation (Slides 1-19)", "blue", [
                "Slides 3-4: Operational Balking Motivation & Objectives",
                "Slides 5-8: Poisson Process, Differential Derivations & Exp Inter-Arrivals (Ross, 2014)",
                "Slides 9-13: 9 Model Assumptions, Flow Balance, Stationarity & Stability Proof (Gross et al., 2008)",
                "Slides 14-19: Discrete-Event Queue Simulator, Snapshot Sampling, 10-Feature Pipeline & Code"
            ]),
            ("Part II: Estimators, Findings & Q&A (Slides 20-45)", "teal", [
                "Slides 20-25: Classical MLE Concavity, Bayesian Priors (SELF/PLF), ML Architectures & Code",
                "Slides 26-32: Classical Convergence, Prior Contrasts & 95% CI Coverage Benchmarks",
                "Slides 33-39: ML Telemetry, +5,070% Sensor Noise Proof, Paper Validation & Runtime",
                "Slides 40-45: Appendix Tables 1-16, Decision Matrix, Future Work & Committee Q&A Bank"
            ])
        ],
        "notes": "Here is our 45-slide roadmap covering 30 minutes: Part I covers full stochastic theory referencing Ross (2014) and Gross et al. (2008), plus our discrete-event queue simulator and feature engineering code. Part II presents all estimator formulations, Bayesian vs. MLE vs. ML findings, full replication of all 16 tables in Ammar et al. (2025), and our decision framework."
    },
    # 3
    {
        "title": "Motivation: Why Classical Queueing Models Fail",
        "section": "Motivation",
        "time": "1:30 - 2:15",
        "transition": "push",
        "layout": "two_cards",
        "cards": [
            ("Real-World Customer Balking", "blue", [
                "Fundamental parameter: traffic intensity ρ = λ / μ (arrival rate / service rate).",
                "Standard M/M/1 assumes infinite patience and explodes when ρ ≥ 1 (L = ρ / (1 - ρ)).",
                "Hospital ERs: crowded waiting rooms trigger patient walkouts, masking true clinical demand.",
                "Cloud Ingress: load balancers throttle or drop TCP requests when queues saturate.",
                "Call Centers: callers hang up upon hearing long estimated waiting times.",
                "Ignoring balking severely underestimates latent arrival pressure!"
            ]),
            ("State-Dependent Balking Rule", "teal", [
                "Upon arrival, customer observes occupancy X(t) = n (including customer in service):",
                "Joining probability:  b_n = 1 / (n + 1)",
                "Balking probability:  1 - b_n = n / (n + 1)",
                "• Empty system (n = 0): customer joins with certainty (b_0 = 1).",
                "• Monotonically declines toward 0 as backlog n grows.",
                "• +1 denominator prevents division by zero and yields exact Poisson equilibrium."
            ])
        ],
        "notes": "In classical patient M/M/1 queues, arrivals join unconditionally and congestion blows up whenever ρ reaches 1. In hospitals, call centers, and cloud clusters, arrivals inspect current queue occupancy n and leave if it looks too long—balking. Following Haight (1957) and Ammar et al. (2025), joining probability is b_n = 1/(n+1)."
    },
    # 4
    {
        "title": "Project Scope, Progression & Core Objectives",
        "section": "Objectives",
        "time": "2:15 - 3:00",
        "transition": "push",
        "layout": "three_rows",
        "top_banner": ("Mid-Semester Baseline -> Final Comparative Benchmark", "Mid-Sem established Poisson postulates, exponential inter-arrivals, 9 assumptions, Poisson(ρ) flow balance, and MLE. Final Project extends this to Bayesian priors (SELF & PLF), ML regressors on sequence telemetry, noise stress tests, and all 16 Paper Tables."),
        "cards": [
            ("Objectives 1 & 2: Theory & Formulations", "blue", [
                "Derive stationary queue occupancy P_n = e^(-ρ) ρ^n / n! and prove stability for all ρ < ∞.",
                "Implement Classical MLE, 3 Bayesian priors (Gamma, Jeffreys, Inverted Beta) under SELF & PLF, and 4 ML models (LR, DT, RF, MLP)."
            ]),
            ("Objectives 3 & 4: Benchmarks & Matrix", "teal", [
                "Execute 5,000-rep Monte Carlo benchmarks for MSE, bias, 95% CI coverage, noise/balking shifts, and latency.",
                "Validate every numerical table (Tables 1-16) from Ammar et al. (2025) and build an engineering selection guide."
            ])
        ],
        "notes": "Our Mid-Semester Report laid the theoretical foundation through Classical MLE. This Final Report completes all four objectives: unconditional stability proof, full Bayesian and ML pipelines, large-scale Monte Carlo evaluation, and a practical engineering decision matrix."
    },
    # 5
    {
        "title": "Counting Process & Five Poisson Postulates (Ross, 2014)",
        "section": "Stochastic Theory",
        "time": "3:00 - 3:45",
        "transition": "wipe",
        "layout": "two_cards",
        "cards": [
            ("Counting Process & Zero-Arrival Law", "blue", [
                "Counting process {N(t), t ≥ 0} records potential arrivals in [0, t]:",
                "• N(t) ∈ {0, 1, 2, ...}, non-decreasing: s < t => N(s) ≤ N(t).",
                "• N(t) - N(s) counts potential arrivals inside (s, t].",
                "Zero-Arrival Probability (derived from Axioms 4 & 5 via Total Probability):",
                "P(N(t+h) - N(t) = 0) = 1 - [λh + o(h)] - o(h) = 1 - λh + o(h)  as h -> 0."
            ]),
            ("Five Foundational Postulates (Ross, 2014)", "teal", [
                "1. Initial Condition: N(0) = 0.",
                "2. Independent Increments: counts over disjoint intervals [t_{i-1}, t_i] are independent.",
                "3. Stationary Increments: distribution of N(t+h) - N(t) depends solely on duration h.",
                "4. One-Event Probability: P(N(t+h) - N(t) = 1) = λh + o(h) as h -> 0.",
                "5. Multiple-Event Probability: P(N(t+h) - N(t) ≥ 2) = o(h), where lim_{h->0} o(h)/h = 0."
            ])
        ],
        "notes": "Following Sheldon Ross (2014) and our Mid-Sem report, potential arrivals form a homogeneous Poisson process N(t) governed by five postulates. By total probability, Axioms 4 and 5 directly imply the zero-arrival probability 1 - λh + o(h)."
    },
    # 6
    {
        "title": "Poisson PMF Derivation — Case n = 0 (Ross, 2014)",
        "section": "Stochastic Theory",
        "time": "3:45 - 4:30",
        "transition": "fade",
        "layout": "two_stacked",
        "cards": [
            ("Differential Equation for P_0(t) = P(N(t) = 0)", "blue", [
                "For zero arrivals in [0, t+h], there must be 0 arrivals in [0, t] AND 0 arrivals in (t, t+h].",
                "By independent and stationary increments:",
                "P_0(t+h) = P(N(t) = 0) · P(N(t+h) - N(t) = 0) = P_0(t)[1 - λh + o(h)] = P_0(t) - λh·P_0(t) + o(h)",
                "Subtract P_0(t) and divide by h > 0:    [P_0(t+h) - P_0(t)] / h = -λ P_0(t) + o(h)/h"
            ]),
            ("Limit h -> 0 and Separable Solution", "teal", [
                "Taking h -> 0 gives:   dP_0(t)/dt = -λ P_0(t)",
                "Separating variables:  dP_0 / P_0 = -λ dt   =>   ln P_0(t) = -λt + C",
                "Applying initial condition P_0(0) = P(N(0) = 0) = 1 yields C = 0, hence:",
                "P_0(t) = e^(-λt)"
            ])
        ],
        "notes": "To derive the Poisson mass function from the postulates, consider n=0. Using independent increments over [0, t] and (t, t+h], letting h shrink to 0 produces dP_0/dt = -λP_0(t), which integrates with P_0(0)=1 to P_0(t) = exp(-λt)."
    },
    # 7
    {
        "title": "Poisson PMF Derivation — General Case n ≥ 1",
        "section": "Stochastic Theory",
        "time": "4:30 - 5:15",
        "transition": "fade",
        "layout": "two_stacked",
        "cards": [
            ("Differential Equation for P_n(t) = P(N(t) = n)", "blue", [
                "State n at t+h occurs via mutually exclusive paths: (n in [0,t], 0 in h), (n-1 in [0,t], 1 in h), or ≥2 in h [prob o(h)]:",
                "P_n(t+h) = P_n(t)[1 - λh + o(h)] + P_{n-1}(t)[λh + o(h)] + o(h)",
                "Subtracting P_n(t), dividing by h, and taking h -> 0:",
                "dP_n(t)/dt + λ P_n(t) = λ P_{n-1}(t)   ==>   d/dt [e^(λt) P_n(t)] = λ e^(λt) P_{n-1}(t)"
            ]),
            ("Mathematical Induction (P_n(0) = 0 for n ≥ 1)", "teal", [
                "Base Case (n = 1): d/dt [e^(λt) P_1(t)] = λ e^(λt) e^(-λt) = λ  =>  P_1(t) = (λt) e^(-λt).",
                "Induction Step: assuming P_{n-1}(t) = [(λt)^(n-1) / (n-1)!] e^(-λt), integrating gives:",
                "e^(λt) P_n(t) = ∫_0^t [λ^n s^(n-1) / (n-1)!] ds = (λt)^n / n!",
                "Therefore:  P_n(t) = (λt)^n e^(-λt) / n!,   and for t = 1:  A = N(1) ~ Poisson(λ)."
            ])
        ],
        "notes": "For n ≥ 1, multiplying the linear differential-difference equation by integrating factor exp(λt) allows exact induction from n=1, proving N(t) follows Poisson(λt). Over unit time, potential arrivals follow Poisson(λ)."
    },
    # 8
    {
        "title": "Exponential Inter-Arrivals & Memoryless Property (Ross, 2014)",
        "section": "Stochastic Theory",
        "time": "5:15 - 6:00",
        "transition": "fade",
        "layout": "two_cards",
        "cards": [
            ("Derivation of Exponential Inter-Arrivals", "blue", [
                "Let T_1 be time until 1st arrival, and T_i the time between (i-1)-th and i-th arrivals.",
                "Event {T_1 > t} occurs iff zero arrivals occur in [0, t]:",
                "P(T_1 > t) = P(N(t) = 0) = P_0(t) = e^(-λt),  t ≥ 0",
                "CDF: F(t) = 1 - e^(-λt)   |   PDF: f(t) = dF/dt = λ e^(-λt)",
                "By stationary & independent increments, T_1, T_2, ... ~ i.i.d. Exp(λ) with E[T_i] = 1/λ, Var(T_i) = 1/λ^2."
            ]),
            ("Memorylessness & Markov Birth-Death Link", "teal", [
                "For any T ~ Exponential(r) and s, t ≥ 0:",
                "P(T > s + t | T > s) = P(T > s + t) / P(T > s) = e^(-r(s+t)) / e^(-rs) = e^(-rt) = P(T > t).",
                "• Elapsed waiting carries ZERO information about remaining wait time.",
                "• Because both inter-arrival gaps and service times are Exponential, future queue evolution depends ONLY on current occupancy X(t) = n (Gross et al., 2008)."
            ])
        ],
        "notes": "From P_0(t) = exp(-λt), we immediately prove inter-arrival times T_i are i.i.d. Exponential(λ). Because exponential distributions are memoryless, system transitions depend only on current queue size n—making X(t) a birth-death Markov process."
    },
    # 9
    {
        "title": "Nine Structural Assumptions of the Queueing Model",
        "section": "Queueing Model",
        "time": "6:00 - 6:45",
        "transition": "push",
        "layout": "two_cards",
        "cards": [
            ("Arrival, Balking & Service Structure", "blue", [
                "1. Potential Arrivals: homogeneous Poisson stream N(t) at rate λ > 0 (Exp(λ) inter-arrivals).",
                "2. Joining / Balking Mechanism: observing occupancy X(t) = n, arrival joins w.p. b_n = 1/(n+1) [equiv. β_n in Ammar et al., 2025] and balks w.p. 1 - b_n = n/(n+1).",
                "3. Effective Arrival Rate: state-dependent birth rate λ_n = λ·b_n = λ/(n+1) for n ≥ 0.",
                "4. Service Process: i.i.d. Exponential(μ) durations with constant rate μ_n = μ > 0 for n ≥ 1."
            ]),
            ("System Architecture & Equilibrium Regime", "teal", [
                "5. Independence: potential arrival stream and service durations are mutually independent.",
                "6. Single Server: c = 1 server processes customers sequentially.",
                "7. Infinite Waiting Room: no physical buffer limit; losses come solely from customer balking.",
                "8. Infinite Calling Source & FCFS Discipline: served First-Come, First-Served.",
                "9. Steady-State Observation: system reaches long-run equilibrium P_n = lim_{t->∞} p_n(t). [Gross et al., 2008; Haight, 1957]"
            ])
        ],
        "notes": "Matching Section 4.5 of our Mid-Sem Report and Gross et al. (2008), these nine structural assumptions separate external Poisson potential arrivals at rate λ from accepted arrivals at state-dependent rate λ_n = λ/(n+1)."
    },
    # 10
    {
        "title": "State Transition Diagram & Forward Flow Balance",
        "section": "Queueing Model",
        "time": "6:45 - 7:30",
        "transition": "fade",
        "layout": "two_stacked",
        "cards": [
            ("Birth-Death Rate Structure over State X(t) ∈ {0, 1, 2, ...}", "blue", [
                "States:  (0)  <-- μ / λ -->  (1)  <-- μ / (λ/2) -->  (2)  <-- μ / (λ/3) -->  (3)  ...  (n)  <-- μ / (λ/(n+1)) -->  (n+1)",
                "• Birth transitions (n -> n+1): customer joins with rate λ_n = λ/(n+1) -> throttles to 0 as n grows.",
                "• Death transitions (n -> n-1): constant server completion rate μ for every occupied state n ≥ 1."
            ]),
            ("Forward Equations & Steady-State Flow Balance (Gross et al., 2008)", "teal", [
                "Let p_n(t) = P(X(t) = n). Flow-in minus flow-out probability rate gives:",
                "• n = 0:  dp_0(t)/dt = μ p_1(t) - λ_0 p_0(t)",
                "• n ≥ 1:  dp_n(t)/dt = λ_{n-1} p_{n-1}(t) + μ p_{n+1}(t) - (λ_n + μ) p_n(t)",
                "At steady state (dp_n/dt = 0, p_n(t) -> P_n), cut balance yields:  λ_n P_n = μ P_{n+1}  =>  P_{n+1} = [ρ/(n+1)] P_n."
            ])
        ],
        "notes": "In our birth-death process, forward equations simply track probability flow into minus flow out of state n. Setting derivatives to zero at stationarity gives local flow balance: rate out λ_n P_n equals rate back μ P_{n+1}."
    },
    # 11
    {
        "title": "Steady-State Solution: Exact Poisson(ρ) Distribution",
        "section": "Queueing Model",
        "time": "7:30 - 8:15",
        "transition": "fade",
        "layout": "split_fig",
        "left_card": ("Exact Poisson Equilibrium Derivation", "blue", [
            "Using P_{n+1} = [ρ / (n+1)] P_n with ρ = λ / μ:",
            "P_1 = ρ P_0,   P_2 = (ρ^2 / 2!) P_0,   ...,   P_n = (ρ^n / n!) P_0.",
            "Normalizing by total probability ∑_{n=0}^∞ P_n = 1:",
            "P_0 · ∑_{n=0}^∞ (ρ^n / n!) = P_0 e^ρ = 1   ==>   P_0 = e^(-ρ).",
            "Hence for all n = 0, 1, 2, ... :",
            "P_n = P(X = n) = e^(-ρ) ρ^n / n!   [X ~ Poisson(ρ)]"
        ]),
        "fig": "fig6_predictive_distribution.png",
        "fig_cap": "Simulated M/M/1 balking queue at ρ=0.8 matches theoretical Poisson(0.8).",
        "notes": "Recursive substitution from state 0 introduces factorials n! in the denominator. Normalizing ∑P_n = 1 gives P_0 = exp(-ρ) and P_n = exp(-ρ)ρ^n/n!, matching the Poisson(ρ) equilibrium confirmed on the right."
    },
    # 12
    {
        "title": "Meaning of Stationarity & Stability vs. Standard M/M/1",
        "section": "Stability Proof",
        "time": "8:15 - 9:00",
        "transition": "wipe",
        "layout": "two_cards",
        "top_banner": ("What Stationarity and Stability Mean", "Stationary: p_n(t) -> P_n settles to a time-invariant equilibrium with ∑ P_n = 1.   |   Stable: backlog never explodes (P_0 > 0, convergent sum, and finite mean queue size L = E[X] < ∞)."),
        "cards": [
            ("Standard Patient M/M/1 (No Balking)", "blue", [
                "Effective arrival rate is constant λ_n = λ.",
                "Normalization sum: P_0 ∑_{n=0}^∞ ρ^n (Geometric Series).",
                "Ratio test: converges IF AND ONLY IF ρ < 1.",
                "When ρ ≥ 1: sum diverges -> P_0 = 0, L = ρ/(1-ρ) -> ∞ (queue explodes!)."
            ]),
            ("M/M/1 Queue with Balking (b_n = 1/(n+1))", "teal", [
                "Effective arrival rate drops: λ_n = λ / (n+1).",
                "Normalization sum: P_0 ∑_{n=0}^∞ ρ^n / n! = P_0 e^ρ (Exponential Series).",
                "Ratio: λ_n / μ = ρ / (n+1) -> 0 as n -> ∞.",
                "Radius of convergence R = ∞: finite for ALL ρ ∈ (0, ∞)!"
            ])
        ],
        "notes": "Let us clearly define stationarity and stability. Unlike a standard patient M/M/1 queue governed by a geometric series that diverges for ρ ≥ 1, balking creates an exponential series with infinite radius of convergence."
    },
    # 13
    {
        "title": "Formal Proof of Unconditional Stability (ρ < ∞)",
        "section": "Stability Proof",
        "time": "9:00 - 9:45",
        "transition": "fade",
        "layout": "two_stacked",
        "cards": [
            ("Three Sufficient Conditions Verified for Every ρ ∈ (0, ∞)", "blue", [
                "1. Convergent Probability Mass: ∑_{n=0}^∞ P_n = e^(-ρ) ∑ ρ^n/n! = e^(-ρ) e^ρ = 1 < ∞. Also λ_n / μ = ρ / (n+1) -> 0 (< 1 whenever n > ρ - 1).",
                "2. Strictly Positive Idle Probability: P_0 = e^(-ρ) > 0 for every finite ρ (e.g., even at ρ = 10, P_0 ≈ 4.54 × 10^(-5) > 0), so the queue always empties repeatedly.",
                "3. Finite Mean Queue Length: L = E[X] = ∑_{n=1}^∞ n [e^(-ρ) ρ^n / n!] = ρ e^(-ρ) ∑_{n=1}^∞ ρ^(n-1)/(n-1)! = ρ < ∞."
            ]),
            ("Physical Mechanism", "teal", [
                "Customer balking provides automatic negative congestion feedback: factorials n! outgrow any power ρ^n, preventing collapse under arbitrarily high nominal arrival overload λ >> μ."
            ])
        ],
        "notes": "Here we prove all three stability criteria for every finite ρ: convergent unit probability mass, strictly positive empty probability P_0 > 0, and strictly finite mean occupancy L = ρ. Balking naturally caps congestion."
    },
    # 14
    {
        "title": "Discrete-Event Queue Simulation Methodology",
        "section": "Simulation & Code",
        "time": "9:45 - 10:30",
        "transition": "push",
        "layout": "two_cards",
        "cards": [
            ("Next-Event Queue Simulator (queue_simulator.py)", "blue", [
                "Class: MM1BalkingDiscreteEventSimulator(lam, mu, seed).",
                "1. Initialize time t = 0, state X = 0, next_arrival ~ Exp(λ).",
                "2. Advance clock to min(next_arrival, next_departure).",
                "3. On Arrival: sample u ~ Uniform(0,1). Join iff u < 1/(X+1) -> X += 1, schedule departure ~ Exp(μ) if X == 1; else count arrival_balked.",
                "4. On Departure: X -= 1; schedule next departure if X > 0.",
                "5. Run 50,000 events and discard 5,000 warmup events."
            ]),
            ("Two-Stage Simulation Design", "teal", [
                "Stage A — Physical Verification Simulator:",
                "Validates empirically that continuous-time Exp(λ) arrivals + balking 1/(n+1) + Exp(μ) service reproduces P_n = Poisson(ρ) and empirical balking fraction.",
                "Stage B — Stationary Monte Carlo Generator:",
                "Calls sample_stationary_queue(ρ, n, 5000) to generate 5,000 independent replications of n well-spaced stationary snapshots for exact estimator MSE & 95% CI evaluation."
            ])
        ],
        "notes": "Let us inspect our exact simulation architecture in src/queue_simulator.py. First, a continuous-time discrete-event simulator steps through 50,000 events after a 5,000-event warmup to verify physical dynamics. Second, sample_stationary_queue generates 5,000 Monte Carlo replications cleanly."
    },
    # 15
    {
        "title": "Code Snippet: Discrete-Event Simulation Loop",
        "section": "Simulation & Code",
        "time": "10:30 - 11:10",
        "transition": "fade",
        "layout": "code_slide",
        "code_caption": "src/queue_simulator.py -> MM1BalkingDiscreteEventSimulator.run_simulation()",
        "code": """while event_count < max_events:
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
                          if current_state > 0 else float('inf'))""",
        "notes": "This is the verbatim next-event loop from src/queue_simulator.py. Notice how join_prob = 1.0 / (current_state + 1.0) governs admission directly upon arrival, while next_departure is set to infinity whenever the server empties."
    },
    # 16
    {
        "title": "Data Generation & Statistical Sampling Bridge",
        "section": "Simulation & Code",
        "time": "11:10 - 11:50",
        "transition": "fade",
        "layout": "code_plus_card",
        "code_caption": "src/queue_simulator.py -> sample_stationary_queue()",
        "code": """def sample_stationary_queue(rho: float, sample_size: int,
                            num_replications: int = 10000, seed: int = None):
    rng = np.random.default_rng(seed)
    return rng.poisson(lam=rho, size=(num_replications, sample_size))""",
        "right_card": ("Sampling Assumption & Stress Data Generation", "teal", [
            "Statistical Bridge (Mid-Sem Sec. 6): continuous observations of X(t) are autocorrelated; discrete inference assumes snapshots x_1,...,x_n are taken at well-spaced steady-state epochs so X_i ~ i.i.d. Poisson(ρ).",
            "Reproducibility: deterministic PCG64 RNG via np.random.default_rng(seed=42).",
            "Sensor Noise Stress Data: X_tilde = X + Poisson(λ_noise) for λ_noise ∈ {0.1, 0.3, 0.5}.",
            "Balking Perturbation Data: altered arrival intensity ρ_eff = ρ(1 - 0.2·δ) for δ ∈ {10%, 30%}, evaluated against true baseline ρ."
        ]),
        "notes": "Crucially matching Section 6 of our Mid-Sem Report, iid Poisson(ρ) sampling is a discrete statistical snapshot assumption at spaced epochs. Under stress testing, we inject additive Poisson sensor noise or balking probability shifts and evaluate estimators against true ρ."
    },
    # 17
    {
        "title": "Code Snippet: 10-Feature Engineering Pipeline",
        "section": "Simulation & Code",
        "time": "11:50 - 12:30",
        "transition": "fade",
        "layout": "code_slide",
        "code_caption": "src/queue_simulator.py -> extract_features_from_sequence(seq)",
        "code": """def extract_features_from_sequence(seq: np.ndarray) -> np.ndarray:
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
                     np.mean(seq[:half]), np.mean(seq[half:])])""",
        "notes": "Our feature extractor transforms any raw queue sequence into a 10-dimensional telemetry vector: sample mean, variance, skewness proxy (mean minus median), idle proportion, congestion proportion (>=2), max backlog, step-difference variance, lag-1 autocorrelation, and first/second half rolling means."
    },
    # 18
    {
        "title": "Experimental Benchmark Suite Overview (experiments.py)",
        "section": "Simulation & Code",
        "time": "12:30 - 13:15",
        "transition": "push",
        "layout": "table_slide",
        "headers": ["Experiment", "Grid / Conditions", "Replications", "Metrics Recorded"],
        "rows": [
            ["Exp 1: Classical & Bayesian", "ρ ∈ {0.2, 0.5, 0.8}, n ∈ {10, 20, 50, 100, 200}", "5,000 reps/cell (500 InvBeta)", "Mean Est., MSE, Bias, Var, 95% CI Width & Cov."],
            ["Exp 2: Machine Learning", "LR, DT, RF, MLP vs. MLE & Bayes (70/15/15 split)", "2,000 seqs/cond (30,000 total)", "Test MSE, MAE, 95% Bootstrap CI, Feature Imp."],
            ["Exp 3: Robustness Stress", "Noise λ_n ∈ {0, 0.1, 0.3, 0.5} + Balk shifts 10%, 30%", "1,500 trials/cond (n=100)", "Out-of-distribution MSE under noise & shifts"],
            ["Exp 4: Runtime Speed", "MLE, Bayes Gamma, InvBeta, LR, DT, RF, MLP", "1,000-pred batches (n=50,100,200)", "Wall-clock execution latency (ms / s)"]
        ],
        "bottom_note": "Companion script src/appendix_simulation.py adds exact Bayesian CI bounds, Beta/InvBeta sweeps (0.5, 1, 2, 3, 5), and bootstrap ML CIs covering all 16 Paper Tables.",
        "notes": "All benchmarks run automatically via src/experiments.py and src/appendix_simulation.py across four experiments plus full Paper Table 1-16 replication."
    },
    # 19
    {
        "title": "ML Training Pipeline & Model Hyperparameters",
        "section": "Simulation & Code",
        "time": "13:15 - 14:00",
        "transition": "fade",
        "layout": "code_plus_card",
        "code_caption": "src/estimators.py -> get_ml_models()",
        "code": """def get_ml_models():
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
  }""",
        "right_card": ("Stratified Training Protocol (experiments.py)", "blue", [
            "Dataset: 2,000 sequences per (ρ, n) condition -> 30,000 sequences × 10 features.",
            "Split: Stratified on ρ into 70% Train (21,000), 15% Val (4,500), 15% Held-out Test (4,500).",
            "Scaling: StandardScaler fit strictly on X_train for LR & MLP; raw scale features for Decision Tree and Random Forest.",
            "Blind Telemetry: Models never observe true λ or μ during inference."
        ]),
        "notes": "Here are the exact scikit-learn hyperparameters in get_ml_models(). All models train strictly on observable telemetry sequences split 70/15/15 stratified on ρ."
    },
    # 20
    {
        "title": "Classical MLE: Log-Likelihood, Optimality & CRLB (Ross, 2014)",
        "section": "Estimators & Code",
        "time": "14:00 - 14:40",
        "transition": "wipe",
        "layout": "two_cards",
        "cards": [
            ("Log-Likelihood & Derivative Verification", "blue", [
                "For i.i.d. stationary snapshots x_1,...,x_n ~ Poisson(ρ) with y = ∑ x_i:",
                "L(ρ | X) = e^(-nρ) ρ^y / ∏ x_i!   =>   ℓ(ρ) = -nρ + y ln ρ - ∑ ln(x_i!)",
                "First derivative = 0:  ℓ'(ρ) = -n + y/ρ = 0   ==>   ρ_hat_MLE = y/n = x_bar.",
                "Second derivative (concavity check): ℓ''(ρ) = -y / ρ^2 < 0 whenever y > 0 (unique global maximum!).",
                "Boundary case y = 0: ℓ(ρ) = -nρ decreases strictly on ρ ≥ 0 => ρ_hat_MLE = 0."
            ]),
            ("Statistical Properties & Failure Modes", "teal", [
                "• Strictly Unbiased: E[ρ_hat_MLE] = ρ.",
                "• Achieves Cramér-Rao Lower Bound: Var(ρ_hat_MLE) = ρ / n.",
                "• Small-Sample Under-Coverage: asymptotic Wald CI x_bar ± 1.96√(x_bar/n) drops to 86.0%-89.5% at n=10 and can dip negative (-0.049 at ρ=0.2).",
                "• Noise Vulnerability: passes additive sensor bias directly into x_bar."
            ])
        ],
        "notes": "As proved in our Mid-Sem report and Ross (2014), Classical MLE maximizes log-likelihood with negative second derivative -y/ρ^2 < 0 to give the sample mean x_bar. It attains the Cramér-Rao bound ρ/n, yet under-covers in small samples and breaks down under sensor noise."
    },
    # 21
    {
        "title": "Bayesian Inference: SELF vs. Precautionary Loss (PLF)",
        "section": "Estimators & Code",
        "time": "14:40 - 15:20",
        "transition": "fade",
        "layout": "two_cards",
        "top_banner": ("Bayes Updating Rule", "With prior density τ(ρ), posterior is g(ρ | x) = L(ρ | x) τ(ρ) / ∫_0^∞ L(ρ | x) τ(ρ) dρ."),
        "cards": [
            ("Squared Error Loss Function (SELF)", "blue", [
                "Symmetric quadratic penalty:  L(ρ_hat, ρ) = (ρ_hat - ρ)^2",
                "Bayes estimator (minimizes posterior MSE):",
                "ρ_hat_SELF = E[ρ | x]",
                "Treats +0.2 over-provisioning and -0.2 under-provisioning equally."
            ]),
            ("Precautionary Loss Function (Norstrom, 1996)", "teal", [
                "Asymmetric penalty:  L_PLF(ρ_hat, ρ) = (ρ_hat - ρ)^2 / ρ_hat",
                "As ρ_hat -> 0, L_PLF -> ∞ (severely penalizes underestimation!).",
                "Bayes estimator:  ρ_hat_PLF = √(E[ρ^2 | x])",
                "By Jensen's inequality, ρ_hat_PLF ≥ ρ_hat_SELF always—guaranteeing a safety margin!"
            ])
        ],
        "notes": "In Bayesian estimation, SELF minimizes expected MSE via the posterior mean E[ρ|x]. Norstrom's Precautionary Loss divides by ρ_hat, heavily penalizing underestimation and yielding √E[ρ^2|x], which exceeds SELF by Jensen's inequality."
    },
    # 22
    {
        "title": "Conjugate Gamma Prior & Objective Jeffreys Prior",
        "section": "Estimators & Code",
        "time": "15:20 - 16:00",
        "transition": "fade",
        "layout": "two_cards",
        "cards": [
            ("1. Conjugate Gamma Prior: Gamma(a, b)", "blue", [
                "τ_G(ρ) = [b^a / Γ(a)] ρ^(a-1) e^(-bρ),   a, b > 0.",
                "Conjugacy yields exact posterior:  ρ | x ~ Gamma(a + y, b + n).",
                "ρ_hat_SELF = (a + y) / (b + n)",
                "ρ_hat_PLF  = √[(a + y)(a + y + 1)] / (b + n)",
                "• Analytic 0.3 ms updates + exact Gamma quantile 95% credible intervals.",
                "• Tested configs: (1,1), (0.4,1), (0.4,0.4), (1,0.4)."
            ]),
            ("2. Objective Jeffreys Prior: τ_J(ρ) ∝ ρ^(-1/2)", "teal", [
                "Derived from Fisher Information I(ρ) = n/ρ:  τ_J(ρ) ∝ √I(ρ) ∝ ρ^(-1/2).",
                "Produces exact Gamma(y + 0.5, n) posterior with ZERO tunable parameters:",
                "ρ_hat_SELF = (y + 0.5) / n",
                "ρ_hat_PLF  = √[(y + 0.5)(y + 1.5)] / n",
                "• Reparameterization-invariant objective baseline.",
                "• Raises n=10 coverage from MLE's 86-89.5% to 93.1-98.5%."
            ])
        ],
        "notes": "Conjugate Gamma and Jeffreys priors both yield closed-form Gamma posteriors in sub-millisecond time. Gamma allows informative domain shrinkage, while Jeffreys requires zero tuning hyperparameters."
    },
    # 23
    {
        "title": "3. Inverted Beta Prior & Numerical Quadrature",
        "section": "Estimators & Code",
        "time": "16:00 - 16:40",
        "transition": "fade",
        "layout": "two_cards",
        "cards": [
            ("Heavy-Tailed Inverted Beta Density", "blue", [
                "τ_B(ρ) = [1 / B(a, b)] · ρ^(a-1) / (1 + ρ)^(a+b),   ρ > 0.",
                "Posterior kernel:  g(ρ | x) ∝ ρ^(a+y-1) (1 + ρ)^(-(a+b)) e^(-nρ).",
                "Analytical ratio via Tricomi confluent hypergeometric U(a,b,z):",
                "ρ_hat_SELF = [(a+y) U(a+b, b-y, n)] / [n U(a+b, b-y+1, n)]."
            ]),
            ("Peak-Centered Quadrature Stability", "teal", [
                "For large sums y, direct ρ^y evaluation overflows IEEE-754 floating-point.",
                "Our implementation shifts the log-kernel by its value at the posterior mode ρ_0 = max(0.01, (a+y-1)/(n+0.1)):",
                "kernel(ρ) = exp(log_k(ρ) - log_k(ρ_0))",
                "Evaluated via scipy.integrate.quad on [0, ∞), achieving strongest small-sample MSE shrinkage (0.0370 at ρ=0.5, n=10) at ~1.9 s batch runtime."
            ])
        ],
        "notes": "The non-conjugate Inverted Beta prior imposes polynomial tail regularization. To prevent numerical overflow in ρ^y during quadrature, we center the log-posterior kernel at its approximate mode before calling scipy.integrate.quad."
    },
    # 24
    {
        "title": "Code Snippet: Classical & Bayesian Estimators",
        "section": "Estimators & Code",
        "time": "16:40 - 17:20",
        "transition": "fade",
        "layout": "code_slide",
        "code_caption": "src/estimators.py -> bayes_gamma() and peak-centered bayes_inverted_beta()",
        "code": """def bayes_gamma(samples, a=1.0, b=1.0, loss='SELF'):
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
        e_rho2 = integrate.quad(lambda r: (r**2) * kern(r), 0, np.inf, limit=200)[0] / denom""",
        "notes": "This code from src/estimators.py implements exact closed-form Gamma updates and overflow-safe peak-centered quadrature for Inverted Beta under both SELF and PLF."
    },
    # 25
    {
        "title": "Machine Learning Formulations & Multi-Feature Advantage",
        "section": "Estimators & Code",
        "time": "17:20 - 18:00",
        "transition": "fade",
        "layout": "two_cards",
        "cards": [
            ("Four Supervised ML Regressors", "blue", [
                "Linear Regression: ordinary least squares over standardized 10-feature vector.",
                "Decision Tree (max_depth=5): orthogonal region splitting across queue statistics.",
                "Random Forest (100 trees, depth=6): bootstrap-aggregated tree ensemble reducing variance.",
                "Neural Network (MLP 64-32-16): ReLU layers with L2 weight decay α = 0.01."
            ]),
            ("How ML Outperforms MLE on Total MSE", "teal", [
                "• The Cramér-Rao theorem binds ONLY strictly unbiased estimators on single i.i.d. variates.",
                "• Tree ensembles and MLPs operate on 10 sequential telemetry features (variance, P_0, skewness, autocorrelation, rolling means).",
                "• Regularized non-linear shrinkage trades negligible bias for dramatic variance reduction—and isolates additive sensor noise!"
            ])
        ],
        "notes": "Committee members often ask how ML beats MLE when MLE achieves the Cramér-Rao bound. The answer is precise: CRLB restricts unbiased single-moment estimators, whereas ML combines 10 sequence telemetry features with regularized bias-variance shrinkage."
    },
    # 26
    {
        "title": "Result 1: Classical MLE O(1/n) MSE Convergence",
        "section": "Classical & Bayes Results",
        "time": "18:00 - 18:35",
        "transition": "wipe",
        "layout": "split_fig",
        "fig": "fig1_mle_convergence.png",
        "left_card": ("Exact Theoretical O(1/n) Variance Match", "blue", [
            "Theoretical law:  MSE(MLE) = Var(x_bar) = ρ / n.",
            "• ρ = 0.2:  0.0199 (n=10)  ->  0.0010 (n=200).",
            "• ρ = 0.5:  0.0494 (n=10)  ->  0.0025 (n=200).",
            "• ρ = 0.8:  0.0810 (n=10)  ->  0.0040 (n=200).",
            "Heavy traffic (ρ=0.8) carries 4× the MSE of ρ=0.2, matching Poisson dispersion Var(X) = ρ."
        ]),
        "fig_cap": "Empirical MSE of MLE scales inversely with sample size n across all ρ.",
        "notes": "Turning to empirical results: MLE MSE follows exact 1/n decay matching theoretical variance ρ/n across all 5 sample sizes and 3 traffic intensities."
    },
    # 27
    {
        "title": "Paper Table 1 vs. Simulation: Classical MLE (All 15 Cells)",
        "section": "Classical & Bayes Results",
        "time": "18:35 - 19:15",
        "transition": "fade",
        "layout": "table_slide",
        "headers": ["ρ", "n", "Paper Est.", "Sim. Est.", "Paper MSE", "Sim. MSE", "MSE Rel. Error"],
        "rows": [
            ["0.2", "10 / 20 / 50", "0.2015 / 0.2003 / 0.2018", "0.1993 / 0.1989 / 0.1991", "0.0198 / 0.0101 / 0.0040", "0.0199 / 0.0100 / 0.0039", "+0.51% / -0.99% / -2.50%"],
            ["0.2", "100 / 200", "0.2005 / 0.2003", "0.1989 / 0.1996", "0.0020 / 0.0010", "0.0020 / 0.0010", "0.00% / 0.00%"],
            ["0.5", "10 / 20 / 50", "0.5018 / 0.5001 / 0.4994", "0.5040 / 0.5008 / 0.4998", "0.0506 / 0.0259 / 0.0102", "0.0494 / 0.0248 / 0.0100", "-2.37% / -4.25% / -1.96%"],
            ["0.5", "100 / 200", "0.4989 / 0.4999", "0.4987 / 0.4991", "0.0050 / 0.0025", "0.0049 / 0.0025", "-2.00% / 0.00%"],
            ["0.8", "10 / 20", "0.7989 / 0.7981", "0.8038 / 0.8027", "0.0800 / 0.0414", "0.0810 / 0.0399", "+1.25% / -3.62%"],
            ["0.8", "50 / 100 / 200", "0.8012 / 0.7992 / 0.7993", "0.7985 / 0.7992 / 0.7992", "0.0159 / 0.0079 / 0.0040", "0.0159 / 0.0079 / 0.0040", "0.00% / 0.00% / 0.00%"]
        ],
        "bottom_note": "Relative MSE deviations stay strictly below 5% (-4.25% to +1.25%) across all 15 configurations, converging to exact 0.00% agreement at n=200.",
        "notes": "Contrasting directly against Paper Table 1 (Ammar et al., 2025), our 5,000-replication Monte Carlo MSE agrees within 5% across all 15 conditions and reaches exact 0.00% deviation by n=200."
    },
    # 28
    {
        "title": "Result 2: Bayesian Loss Functions (SELF vs. PLF at ρ = 0.2)",
        "section": "Classical & Bayes Results",
        "time": "19:15 - 19:50",
        "transition": "fade",
        "layout": "fig_slide",
        "fig": "fig2_bayesian_loss_functions.png",
        "fig_cap": "Gamma(1,1) SELF vs. PLF at ρ=0.2: SELF gives lower MSE (0.0216 vs. 0.0297 at n=10), while PLF injects precautionary positive bias (+0.1136 vs. +0.0721) to prevent underestimation.",
        "notes": "Comparing SELF vs. PLF under Gamma(1,1) at ρ=0.2: SELF minimizes MSE at every n, while PLF systematically adds positive bias when sample uncertainty is high (n=10) and tapers smoothly as n reaches 200."
    },
    # 29
    {
        "title": "Why Three Priors & Two Loss Functions? Graphical Contrast",
        "section": "Classical & Bayes Results",
        "time": "19:50 - 20:30",
        "transition": "fade",
        "layout": "fig_slide",
        "fig": "fig10_priors_loss_comparison.png",
        "fig_cap": "Distinct Roles at n=10: Jeffreys = objective zero-hyperparameter coverage (93-99%); Gamma(0.4,1) = analytic 0.3 ms shrinkage (-17% MSE); InvBeta(2,2) = maximum small-n shrinkage (0.0370 vs. 0.0494 MLE); SELF vs. PLF = accuracy vs. conservative bias.",
        "notes": "This graphical contrast answers why we benchmarked three prior families and two losses. Each prior solves a distinct practical constraint: Jeffreys needs zero parameters, Gamma gives instant conjugacy, and Inverted Beta maximizes variance reduction."
    },
    # 30
    {
        "title": "Small-Sample Priors & Loss Summary Table (n = 10, ρ = 0.5)",
        "section": "Classical & Bayes Results",
        "time": "20:30 - 21:05",
        "transition": "fade",
        "layout": "table_slide",
        "headers": ["Estimator / Prior", "MSE (SELF)", "MSE (PLF)", "Bias (SELF)", "Bias (PLF)", "95% Cov.", "Primary Operational Strength"],
        "rows": [
            ["Classical MLE (Ref.)", "0.0494", "—", "+0.0040", "—", "87.3%", "Unbiased baseline; under-covers"],
            ["Jeffreys (∝ ρ^(-1/2))", "0.0523", "0.0602", "+0.0540", "+0.1015", "93.1%", "Objective; zero hyperparameters"],
            ["Gamma (1, 1)", "0.0432", "0.0497", "+0.0491", "+0.0925", "98.0%", "Fast analytic conjugacy (0.3 ms)"],
            ["Gamma (0.4, 1)", "0.0408", "0.0426", "-0.0055", "+0.0377", "94.7%", "Tuned low-traffic MSE reduction"],
            ["InvBeta (1, 1)", "0.0403", "0.0442", "+0.0160", "+0.0599", "96.4%", "Flexible polynomial tail regularization"],
            ["InvBeta (2, 2)", "0.0370", "0.0432", "+0.0464", "+0.0877", "96.4%", "Lowest MSE (-25% vs. MLE); ~1.9 s"]
        ],
        "bottom_note": "Informative Gamma(0.4,1) and heavy-tailed InvBeta(2,2) cut small-sample MSE by 17%-25% relative to MLE while maintaining 94.7%-98.0% interval coverage.",
        "notes": "Numerically at ρ=0.5, n=10: Classical MLE under-covers at 87.3% with MSE 0.0494, whereas InvBeta(2,2) drops MSE by 25% to 0.0370 with 96.4% coverage, and PLF adds +0.038 to +0.102 protective bias."
    },
    # 31
    {
        "title": "Comprehensive Benchmark: 95% Interval Coverage & Bias",
        "section": "Classical & Bayes Results",
        "time": "21:05 - 21:40",
        "transition": "fade",
        "layout": "fig_slide",
        "fig": "fig11_ci_coverage_and_bias.png",
        "fig_cap": "At n=10, Classical MLE's Wald CI drops to 86.0%-89.5% coverage due to Poisson skewness & zero-inflation, while Bayesian credible intervals hold >= 93.1% and prior bias vanishes as O(1/n).",
        "notes": "Here we address Objective 3 directly: MLE confidence intervals suffer substantial under-coverage at n=10 due to discrete Poisson skew, while Bayesian intervals achieve nominal >=93.1% coverage cleanly."
    },
    # 32
    {
        "title": "MSE, Bias, Width & Coverage Table (5,000 MC Reps)",
        "section": "Classical & Bayes Results",
        "time": "21:40 - 22:15",
        "transition": "fade",
        "layout": "table_slide",
        "headers": ["ρ", "Estimator (Loss)", "MSE (n=10)", "Bias (n=10)", "95% Cov. (n=10)", "Width (n=10)", "MSE (n=200)", "95% Cov. (n=200)"],
        "rows": [
            ["0.2", "Classical MLE", "0.0199", "-0.0007", "86.0%", "0.4962", "0.0010", "94.2%"],
            ["0.2", "Gamma(1,1) (SELF)", "0.0216", "+0.0721", "94.5%", "0.5814", "0.0010", "95.2%"],
            ["0.2", "Jeffreys (SELF)", "0.0223", "+0.0493", "98.5%", "0.5712", "0.0010", "94.1%"],
            ["0.2", "InvBeta(1,1) (SELF)", "0.0174", "+0.0613", "100.0%", "0.5451", "0.0010", "96.2%"],
            ["0.5", "Classical MLE", "0.0494", "+0.0040", "87.3%", "0.8552", "0.0025", "94.1%"],
            ["0.5", "Gamma(1,1) (SELF)", "0.0432", "+0.0491", "98.0%", "0.8473", "0.0025", "95.2%"],
            ["0.5", "Gamma(1,1) (PLF)", "0.0497", "+0.0925", "98.0%", "0.8473", "0.0025", "95.2%"],
            ["0.5", "InvBeta(1,1) (SELF)", "0.0403", "+0.0160", "96.4%", "0.8320", "0.0026", "94.6%"],
            ["0.8", "Classical MLE", "0.0810", "+0.0038", "89.5%", "1.0928", "0.0040", "94.4%"],
            ["0.8", "Gamma(1,1) (SELF)", "0.0674", "+0.0216", "94.2%", "1.0471", "0.0040", "95.1%"],
            ["0.8", "InvBeta(1,1) (SELF)", "0.0721", "+0.0056", "95.2%", "1.0649", "0.0038", "96.2%"]
        ],
        "bottom_note": "By n=200, Bayesian prior bias shrinks below 0.004 and MSE converges with MLE while keeping tight, calibrated ~95% credible bounds.",
        "notes": "Across all 3 ρ values, notice how once ρ >= 0.5 Bayesian intervals achieve BOTH higher coverage (94-98% vs. 87-89%) AND narrower widths (0.8320 for InvBeta vs. 0.8552 for MLE)!"
    },
    # 33
    {
        "title": "Result 3: ML vs. Classical & Bayesian MSE Comparison",
        "section": "ML & Robustness",
        "time": "22:15 - 22:55",
        "transition": "wipe",
        "layout": "fig_slide",
        "fig": "fig3_ml_model_comparison.png",
        "fig_cap": "n=10: Neural Net (0.0242) & Random Forest (0.0253) cut MLE (0.0478) error ~50% at ρ=0.5; DT (0.0275) & RF (0.0282) cut MLE (0.0920) by >3× at ρ=0.8.  n=200: RF reaches 0.55×10^-3 vs. MLE 2.75×10^-3 (5× improvement).",
        "notes": "Operating strictly on observable sequence features, ML regressors deliver massive gains: cutting MLE MSE roughly in half at n=10, ρ=0.5, over 3-fold at ρ=0.8, and reaching 0.55 × 10^-3 at n=200!"
    },
    # 34
    {
        "title": "ML Sample Size Scaling & Feature Importance",
        "section": "ML & Robustness",
        "time": "22:55 - 23:30",
        "transition": "fade",
        "layout": "dual_figs",
        "fig1": "fig4_sample_size_scaling_ml.png",
        "cap1": "ML MSE decreases cleanly across n = 10 -> 200.",
        "fig2": "fig5_feature_importance.png",
        "cap2": "RF assigns 97.6% importance to Mean Queue Length + 2.4% higher-order features (skewness 0.9%, lag-1 autocorr 0.4%, max 0.3%, diff var 0.2%).",
        "notes": "Feature importance decomposition explains why ML improves on simple sample averaging: Mean Queue Length provides the 97.6% anchor, while higher-order skewness, autocorrelation, and max backlog perform fine non-linear shrinkage."
    },
    # 35
    {
        "title": "Posterior Predictive Distribution Validation (ρ = 0.8)",
        "section": "ML & Robustness",
        "time": "23:30 - 24:05",
        "transition": "fade",
        "layout": "split_fig",
        "fig": "fig6_predictive_distribution.png",
        "left_card": ("Queue Occupancy Reconstruction", "teal", [
            "Comparing empirical simulated queue histogram (ρ = 0.8) against predictive Poisson distribution parameterized by ML estimate ρ_hat_ML:",
            "• Empty-system probability P_0 = e^(-0.8) ≈ 0.449 matches seamlessly.",
            "• High-backlog tail probabilities (X ≥ 3) track closely without systematic skew.",
            "• Confirms end-to-end fidelity of feature-based inference."
        ]),
        "fig_cap": "Overlay of simulated occupancy vs. predicted Poisson(ρ_hat_ML) distribution.",
        "notes": "Even without knowing λ or μ, feeding the ML predicted ρ_hat back into the analytical Poisson distribution reproduces the exact simulated empirical queue occupancy profile."
    },
    # 36
    {
        "title": "Result 4: Stress Testing under Noise & Balking Shifts",
        "section": "ML & Robustness",
        "time": "24:05 - 24:45",
        "transition": "fade",
        "layout": "fig_slide",
        "fig": "fig7_robustness_analysis.png",
        "fig_cap": "Under Poisson sensor noise λ_noise=0.5 (ρ=0.5, n=100), MLE & Bayes SELF surge to MSE ≈ 0.2570 (+5,070%), whereas Neural Net (0.0839) & Random Forest (0.0859) slash error by 67.4%. Under 30% balking shift, RF MSE = 0.0019 vs. MLE 0.0056.",
        "notes": "In stress tests, Classical MLE and Bayesian SELF collapse under additive Poisson sensor noise (MSE jumps to 0.2570), while Neural Networks and Random Forests retain MSE ~0.084—cutting error by 67.4%."
    },
    # 37
    {
        "title": "Mathematical Proof: Why Classical MLE Surges +5,070% Under Noise",
        "section": "ML & Robustness",
        "time": "24:45 - 25:30",
        "transition": "fade",
        "layout": "two_cards",
        "cards": [
            ("Exact MSE Bias-Variance Decomposition (ρ=0.5, n=100)", "blue", [
                "Clean baseline: MSE_clean = ρ/n = 0.5/100 = 0.005000 (Simulated: 0.004971).",
                "Inject independent sensor noise ε_i ~ Poisson(0.5):",
                "X_tilde = X_i + ε_i  =>  E[ρ_hat_MLE] = 0.5 + 0.5 = 1.0.",
                "Systematic Bias = +0.5  =>  Bias^2 = (0.5)^2 = 0.2500.",
                "Variance = (0.5 + 0.5)/100 = 0.0100.",
                "Predicted MSE = Bias^2 + Var = 0.2500 + 0.0100 = 0.2600!"
            ]),
            ("Simulated Verification & ML Defense", "teal", [
                "Observed clean MSE: 0.004971 (reported 0.0050).",
                "Observed noisy MSE: 0.257011 (reported 0.2570).",
                "Exact surge = (0.257011 - 0.004971) / 0.004971 = +5,070% (51.7×).",
                "Why ML resists: noise alters variance, P_0, and step-difference variance asymmetrically relative to mean inflation, enabling partial denoising!"
            ])
        ],
        "notes": "This slide gives the complete mathematical proof answering whether the +5,070% MSE jump is justifiable: Bias^2 alone is 0.25 plus variance 0.01 = 0.260 theoretically, matching our simulated 0.257011 (up from 0.004971) to three significant figures!"
    },
    # 38
    {
        "title": "Paper Table 11 Validation with 95% CIs (ρ = 0.5)",
        "section": "ML & Robustness",
        "time": "25:30 - 26:10",
        "transition": "fade",
        "layout": "split_table_fig",
        "fig": "fig9_paper_vs_simulation.png",
        "headers": ["Model (n=10, ρ=0.5)", "Paper MSE [95% CI]", "Sim. MSE [95% CI]"],
        "rows": [
            ["Linear Regression", "0.058 [0.054, 0.062]", "0.0309 [0.0269, 0.0353]"],
            ["Decision Tree", "0.052 [0.048, 0.056]", "0.0265 [0.0237, 0.0294]"],
            ["Random Forest", "0.047 [0.043, 0.051]", "0.0253 [0.0227, 0.0280]"],
            ["Neural Network", "0.045 [0.041, 0.049]", "0.0242 [0.0216, 0.0268]"],
            ["Classical MLE", "0.050 [0.047, 0.053]", "0.0478 [0.0411, 0.0551]"],
            ["Bayesian SELF", "0.060 [0.056, 0.064]", "0.0407 [0.0345, 0.0477]"]
        ],
        "bottom_note": "Both Ammar et al. (2025) and our pipeline consistently rank Neural Net & Random Forest strictly ahead of MLE and Bayes across clean & noisy tests.",
        "notes": "Contrasting Paper Table 11 alongside 95% bootstrap confidence intervals confirms full qualitative alignment: ML regressors lead every classical baseline."
    },
    # 39
    {
        "title": "Result 5: Computational Runtime Latency (1,000-Batch)",
        "section": "ML & Robustness",
        "time": "26:10 - 26:45",
        "transition": "fade",
        "layout": "split_fig",
        "fig": "fig8_computational_efficiency.png",
        "left_card": ("Wall-Clock Latency Benchmark (n = 200)", "blue", [
            "• Linear Reg / Decision Tree: 0.008 - 0.009 ms",
            "• Classical MLE: 0.019 ms",
            "• Neural Network Inference: 0.051 ms",
            "• Analytic Bayes Gamma: 0.29 ms",
            "• Random Forest (100 trees): 0.536 ms",
            "• Bayes Inverted Beta (Quad): 1.911 seconds",
            "Pre-trained ML inference executes >3,500× faster than non-conjugate Bayesian quadrature!"
        ]),
        "fig_cap": "Runtime scaling across n ∈ {50, 100, 200} batches of 1,000 predictions.",
        "notes": "In real-time telemetry, latency matters. Classical MLE, analytic Gamma Bayes, and pre-trained ML execute in sub-millisecond time, whereas non-conjugate Inverted Beta quadrature requires nearly 2 seconds per batch."
    },
    # 40
    {
        "title": "Appendix Synthesis: Paper Tables 1-9 (Classical & Bayesian)",
        "section": "Synthesis & Q&A",
        "time": "26:45 - 27:25",
        "transition": "wipe",
        "layout": "fig_slide",
        "fig": "fig12_appendix_bayesian_comparison.png",
        "fig_cap": "Tables A.1-A.9 vs. Paper: Jeffreys matches almost identically (0.2493 vs. 0.2495 SELF; 0.2937 vs. 0.2939 PLF at n=10); Gamma & InvBeta match MSE=0.0010 by n=200, and Bayesian 95% CrIs stay >0 while MLE Wald dips negative (-0.049) at n=10, ρ=0.2.",
        "notes": "Appendix Tables A.1 through A.9 verify every Bayesian benchmark in Ammar et al. (2025) complete with 95% credible intervals. Notice Jeffreys replicates the paper down to the 4th decimal place."
    },
    # 41
    {
        "title": "Appendix Synthesis: Paper Tables 10-16 (ML, Stress & Speed)",
        "section": "Synthesis & Q&A",
        "time": "27:25 - 28:00",
        "transition": "fade",
        "layout": "fig_slide",
        "fig": "fig13_appendix_ml_robustness_runtime.png",
        "fig_cap": "Tables A.10-A.16 replicate pooled MSE, per-(n,ρ) breakdowns, feature ranking, noise/balking trajectories, and speed hierarchy. Complete provenance mapping is documented in TABLE_GENERATION_GUIDE.md.",
        "notes": "Appendix Tables A.10-A.16 confirm every ML, stress-test, and runtime table in the paper, with exact script-to-table provenance recorded in TABLE_GENERATION_GUIDE.md."
    },
    # 42
    {
        "title": "Operational Decision Matrix: Accuracy vs. Interpretability",
        "section": "Synthesis & Q&A",
        "time": "28:00 - 28:35",
        "transition": "push",
        "layout": "table_slide",
        "headers": ["Criterion", "Classical MLE", "Bayes (SELF)", "Bayes (PLF)", "ML (RF / MLP)"],
        "rows": [
            ["Formulation", "Sample mean x_bar", "E[ρ | x]", "√(E[ρ^2 | x])", "10-feature regressor"],
            ["Prior Knowledge", "None", "Gamma / InvBeta", "Gamma / InvBeta", "Training distribution"],
            ["Uncertainty Bounds", "Asymptotic (86-89% @ n=10)", "Exact 95% CrI (≥93%)", "Exact 95% CrI (≥93%)", "Bootstrap / Ensemble"],
            ["Risk Protection", "Symmetric", "Symmetric", "Positive Safety Bias", "Symmetric"],
            ["Noise Resilience", "Low (+5,070% MSE)", "Low-Moderate", "Low-Moderate", "High (-67.4% MSE)"],
            ["Latency (n=200)", "0.019 ms", "0.29 ms / 1.9 s", "0.29 ms / 1.9 s", "0.05 - 0.54 ms"],
            ["Best Deployment", "Clean large-n IoT", "Small-n regulated logs", "Critical ICU / Dispatch", "Noisy cloud telemetry"]
        ],
        "bottom_note": "Decision Rule: MLE for clean embedded edge; Bayesian PLF where under-provisioning is dangerous; RF/MLP for noisy sensor telemetry.",
        "notes": "This decision matrix synthesizes our entire study for system architects: pick MLE for clean large samples, Bayesian PLF when underestimating congestion carries severe clinical or SLA penalties, and RF/MLP for noisy streams."
    },
    # 43
    {
        "title": "Conclusions & Verification of All Four Project Objectives",
        "section": "Synthesis & Q&A",
        "time": "28:35 - 29:05",
        "transition": "fade",
        "layout": "two_cards",
        "cards": [
            ("Objectives 1 & 2 Achieved", "blue", [
                "1. Mathematical Formulation & Stability: derived X ~ Poisson(ρ) via flow balance and proved stability for all ρ < ∞ (Ross, 2014; Gross et al., 2008).",
                "2. Multi-Paradigm Estimators: implemented MLE (ℓ''<0), closed-form Gamma & Jeffreys, peak-centered InvBeta quadrature (SELF & PLF), and LR/DT/RF/MLP."
            ]),
            ("Objectives 3 & 4 Achieved", "teal", [
                "3. Empirical Monte Carlo Benchmarks: verified MSE, bias, ≥93.1% Bayes coverage vs. 86-89.5% MLE coverage at n=10, -67.4% noisy ML advantage, runtime, and Paper Tables 1-16.",
                "4. Operational Framework: quantified accuracy, uncertainty calibration, and runtime trade-offs."
            ])
        ],
        "notes": "Every objective laid out in Section 1.2 is fully achieved and cross-checked mathematically, programmatically, and visually against Ammar et al. (2025)."
    },
    # 44
    {
        "title": "Future Work & Research Extensions",
        "section": "Synthesis & Q&A",
        "time": "29:05 - 29:35",
        "transition": "fade",
        "layout": "two_cards",
        "cards": [
            ("Queueing Theory Extensions", "blue", [
                "Customer Reneging (M/M/1+M): already-queued customers abandon after Exp(θ) patience, changing backward rates to μ + (n-1)θ (n ≥ 1) and shifting away from pure Poisson.",
                "Multi-Server Impatient Queues (M/M/c): extending ρ = λ/(cμ) estimation to parallel hospital/cloud servers.",
                "Non-Markovian Systems (M/G/1, GI/G/1): settings without closed likelihoods where sequence ML thrives."
            ]),
            ("Algorithmic & Applied Extensions", "teal", [
                "Time-Varying Arrival Rates λ(t): sliding-window Bayesian updating & Kalman filtering for bursty diurnal traffic.",
                "Hybrid Bayesian Neural Networks (BNNs): uniting ML noise resilience with calibrated posterior/conformal intervals.",
                "Real Telemetry Benchmarks: validation on anonymized hospital ED triage logs and cloud API gateways."
            ])
        ],
        "notes": "Looking forward, incorporating customer reneging—abandonment after joining—along with multi-server M/M/c queues, time-varying traffic, and Hybrid Bayesian Neural Networks represents an exciting path ahead."
    },
    # 45
    {
        "title": "Committee Q&A Quick-Reference Summary",
        "section": "Defense Q&A",
        "time": "29:35 - 30:00",
        "transition": "fade",
        "layout": "two_stacked",
        "cards": [
            ("Anticipated Committee Questions (Slide References Ready)", "blue", [
                "Q1 (Poisson vs. Geometric): joining rule b_n = 1/(n+1) throttles births to λ/(n+1), multiplying to ρ^n/n! and normalizing to e^(-ρ) ρ^n / n! (Slides 10-13).",
                "Q2 (Why ML beats MLE despite CRLB): CRLB bounds unbiased i.i.d. point estimators; ML applies regularized shrinkage over 10 sequential telemetry features (Slides 17, 25, 34).",
                "Q3 (Why +5,070% MLE surge under noise): E[x_bar_noisy] = 0.5 + 0.5 = 1.0 => Bias^2 = 0.25 + Var 0.01 = 0.260 vs. 0.0050 clean (Slide 37).",
                "Q4 (Why 3 priors & 2 losses): Jeffreys (0-param ≥93% cov), Gamma (0.3 ms analytic), InvBeta (0.0370 min MSE); SELF (MSE) vs. PLF (safety margin) (Slides 21, 29, 30)."
            ]),
            ("Thank You! Questions & Discussion Welcome", "teal", [
                "Sachin Kumar Sah (2023UMA0234)  |  Nishchay Chaudhary (2023UMA0226)  |  Supervisor: Dr. Nitin — Dept. of Mathematics & Computing, IIT Jammu."
            ])
        ],
        "notes": "Thank you very much, Dr. Nitin and respected committee members. We have this quick-reference Q&A summary slide ready and welcome your questions."
    }
]


# ==============================================================================
# 1. BUILD EDITABLE ANIMATED POWERPOINT (.pptx)
# ==============================================================================
def _add_header_footer(slide, title_text, slide_num, total_slides):
    # Subtle off-white background
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = C_BG

    # Top navy header banner
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.88))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = C_NAVY
    hdr.line.fill.background()
    tf = hdr.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.45)
    tf.margin_top = Inches(0.16)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title_text
    r.font.name = "Calibri"
    r.font.size = Pt(22)
    r.font.bold = True
    r.font.color.rgb = C_WHITE

    # Teal accent line below header
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.88), Inches(13.333), Inches(0.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_TEAL
    bar.line.fill.background()

    # Footer bar
    ftr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.16), Inches(13.333), Inches(0.34))
    ftr.fill.solid()
    ftr.fill.fore_color.rgb = C_NAVY
    ftr.line.fill.background()
    ftf = ftr.text_frame
    ftf.margin_left = Inches(0.4)
    ftf.margin_right = Inches(0.4)
    ftf.margin_top = Inches(0.04)
    fp = ftf.paragraphs[0]
    fr = fp.add_run()
    fr.text = f"Sachin Kumar Sah & Nishchay Chaudhary  |  B.Tech. Project Defense (IIT Jammu)  |  Slide {slide_num} / {total_slides}"
    fr.font.name = "Calibri"
    fr.font.size = Pt(11)
    fr.font.color.rgb = C_WHITE
    fp.alignment = PP_ALIGN.CENTER


def _add_card(slide, left, top, width, height, title, tone, bullets, font_size=13):
    bg_col = C_CARD_BLUE if tone == "blue" else C_CARD_TEAL
    hdr_col = C_NAVY if tone == "blue" else C_TEAL

    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = bg_col
    card.line.color.rgb = C_BORDER
    card.line.width = Pt(1)

    tf = card.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.2)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.14)
    tf.margin_bottom = Inches(0.1)

    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = title
    r0.font.name = "Calibri"
    r0.font.size = Pt(font_size + 2)
    r0.font.bold = True
    r0.font.color.rgb = hdr_col
    p0.space_after = Pt(6)

    for line in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(4)
        r = p.add_run()
        r.text = line
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.font.color.rgb = C_DARK
    return card


def _add_code_box(slide, left, top, width, height, caption, code_text, font_size=11.5):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.adjustments[0] = 0.02
    box.fill.solid()
    box.fill.fore_color.rgb = C_CODE_BG
    box.line.color.rgb = C_TEAL
    box.line.width = Pt(1.2)

    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.22)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.14)

    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = f"# {caption}"
    r0.font.name = "Consolas"
    r0.font.size = Pt(font_size)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(94, 234, 212)
    p0.space_after = Pt(6)

    for line in code_text.splitlines():
        p = tf.add_paragraph()
        p.space_after = Pt(1)
        r = p.add_run()
        r.text = line if line else " "
        r.font.name = "Consolas"
        r.font.size = Pt(font_size)
        r.font.color.rgb = C_CODE_FG
    return box


def _add_table(slide, left, top, width, height, headers, rows, font_size=11.5):
    nrows = len(rows) + 1
    ncols = len(headers)
    tbl_shape = slide.shapes.add_table(nrows, ncols, Inches(left), Inches(top), Inches(width), Inches(height))
    table = tbl_shape.table
    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = C_WHITE

    for r_idx, row in enumerate(rows, start=1):
        bg = C_WHITE if r_idx % 2 == 1 else C_CARD_BLUE
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            r.font.name = "Calibri"
            r.font.size = Pt(font_size - 0.5)
            r.font.color.rgb = C_DARK
            if c_idx == 0:
                r.font.bold = True
    return tbl_shape


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    total = len(SLIDES)

    for idx, s in enumerate(SLIDES, start=1):
        slide = prs.slides.add_slide(blank)
        anim_ids = []

        if s["layout"] == "title_slide":
            bg = slide.background
            bg.fill.solid()
            bg.fill.fore_color.rgb = C_NAVY
            accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.28), Inches(7.5))
            accent.fill.solid()
            accent.fill.fore_color.rgb = C_TEAL
            accent.line.fill.background()

            box = slide.shapes.add_textbox(Inches(0.85), Inches(1.1), Inches(11.7), Inches(5.6))
            tf = box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = s["title"]
            r.font.name = "Calibri"
            r.font.size = Pt(34)
            r.font.bold = True
            r.font.color.rgb = C_WHITE
            p.space_after = Pt(12)

            ps = tf.add_paragraph()
            rs = ps.add_run()
            rs.text = s["subtitle"]
            rs.font.name = "Calibri"
            rs.font.size = Pt(19)
            rs.font.color.rgb = RGBColor(153, 246, 228)
            ps.space_after = Pt(24)

            for m_i, m in enumerate(s["meta"]):
                pm = tf.add_paragraph()
                rm = pm.add_run()
                rm.text = m
                rm.font.name = "Calibri"
                rm.font.size = Pt(15 if m_i != 3 else 16)
                rm.font.bold = (m_i in (0, 3))
                rm.font.color.rgb = C_WHITE if m_i < 4 else RGBColor(203, 213, 225)
                pm.space_after = Pt(7)
            anim_ids.append(box.shape_id)

        else:
            _add_header_footer(slide, s["title"], idx, total)
            top_y = 1.12

            if "top_banner" in s:
                b_title, b_text = s["top_banner"]
                b = _add_card(slide, 0.45, top_y, 12.43, 0.92, b_title, "blue", [b_text], font_size=12.5)
                top_y += 1.05

            avail_h = 6.95 - top_y
            layout = s["layout"]

            if layout in ("two_cards", "three_rows"):
                c1, c2 = s["cards"]
                s1 = _add_card(slide, 0.45, top_y, 6.08, avail_h, c1[0], c1[1], c1[2], font_size=13.5)
                s2 = _add_card(slide, 6.80, top_y, 6.08, avail_h, c2[0], c2[1], c2[2], font_size=13.5)
                anim_ids.extend([s1.shape_id, s2.shape_id])

            elif layout == "two_stacked":
                c1, c2 = s["cards"]
                h1 = avail_h * 0.55
                h2 = avail_h * 0.41
                s1 = _add_card(slide, 0.45, top_y, 12.43, h1, c1[0], c1[1], c1[2], font_size=13)
                s2 = _add_card(slide, 0.45, top_y + h1 + 0.18, 12.43, h2, c2[0], c2[1], c2[2], font_size=12.5)
                anim_ids.extend([s1.shape_id, s2.shape_id])

            elif layout == "split_fig":
                lc = s["left_card"]
                s1 = _add_card(slide, 0.45, top_y, 5.5, avail_h, lc[0], lc[1], lc[2], font_size=13)
                fig_path = os.path.join(FIG_DIR, s["fig"])
                pic = slide.shapes.add_picture(fig_path, Inches(6.15), Inches(top_y + 0.05), width=Inches(6.7))
                cap = _add_card(slide, 6.15, top_y + avail_h - 0.72, 6.7, 0.72, "Observation", "teal", [s["fig_cap"]], font_size=11.5)
                anim_ids.extend([pic.shape_id, cap.shape_id])

            elif layout == "fig_slide":
                fig_path = os.path.join(FIG_DIR, s["fig"])
                pic = slide.shapes.add_picture(fig_path, Inches(1.45), Inches(top_y), height=Inches(4.78))
                cap = _add_card(slide, 0.45, top_y + 4.90, 12.43, 0.92, "Key Finding", "teal", [s["fig_cap"]], font_size=12.5)
                anim_ids.extend([pic.shape_id, cap.shape_id])

            elif layout == "dual_figs":
                p1 = slide.shapes.add_picture(os.path.join(FIG_DIR, s["fig1"]), Inches(0.45), Inches(top_y), width=Inches(6.05))
                p2 = slide.shapes.add_picture(os.path.join(FIG_DIR, s["fig2"]), Inches(6.82), Inches(top_y), width=Inches(6.05))
                c1 = _add_card(slide, 0.45, top_y + 4.65, 6.05, 1.15, "Scaling Behavior", "blue", [s["cap1"]], font_size=12)
                c2 = _add_card(slide, 6.82, top_y + 4.65, 6.05, 1.15, "Feature Importance", "teal", [s["cap2"]], font_size=12)
                anim_ids.extend([p1.shape_id, p2.shape_id, c2.shape_id])

            elif layout == "code_slide":
                cb = _add_code_box(slide, 0.45, top_y, 12.43, avail_h, s["code_caption"], s["code"], font_size=12)
                anim_ids.append(cb.shape_id)

            elif layout == "code_plus_card":
                cb = _add_code_box(slide, 0.45, top_y, 6.35, avail_h, s["code_caption"], s["code"], font_size=11.5)
                rc = s["right_card"]
                c2 = _add_card(slide, 7.00, top_y, 5.88, avail_h, rc[0], rc[1], rc[2], font_size=12.5)
                anim_ids.extend([cb.shape_id, c2.shape_id])

            elif layout == "table_slide":
                tbl_h = min(4.65, 0.48 + 0.36 * len(s["rows"]))
                fs = 10.5 if len(s["rows"]) > 7 else 11.5
                t1 = _add_table(slide, 0.45, top_y, 12.43, tbl_h, s["headers"], s["rows"], font_size=fs)
                c1 = _add_card(slide, 0.45, top_y + tbl_h + 0.16, 12.43, avail_h - tbl_h - 0.16, "Takeaway", "teal", [s["bottom_note"]], font_size=12.5)
                anim_ids.extend([t1.shape_id, c1.shape_id])

            elif layout == "split_table_fig":
                p1 = slide.shapes.add_picture(os.path.join(FIG_DIR, s["fig"]), Inches(0.45), Inches(top_y + 0.1), width=Inches(6.2))
                t1 = _add_table(slide, 6.82, top_y, 6.06, 3.3, s["headers"], s["rows"], font_size=11)
                c1 = _add_card(slide, 6.82, top_y + 3.5, 6.06, avail_h - 3.5, "Validation Consensus", "teal", [s["bottom_note"]], font_size=12)
                anim_ids.extend([t1.shape_id, c1.shape_id])

        # Embed speaker notes on every slide
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = f"[{s['time']}] {s['notes']}"

        # Attach OOXML slide transition + entrance animations
        add_ooxml_transition_and_animations(slide, s.get("transition", "fade"), anim_ids)

    out_pptx = os.path.join(PRES_DIR, "BTP_Final_Defense.pptx")
    prs.save(out_pptx)
    print(f"Saved animated PowerPoint presentation ({len(SLIDES)} slides): {out_pptx}")


# ==============================================================================
# 2. BUILD INTERACTIVE ANIMATED HTML5 DECK (presentation/slides.html)
# ==============================================================================
def _render_card_html(title, tone, bullets, step_idx):
    cls = "card-blue" if tone == "blue" else "card-teal"
    items = "".join(f"<li>{html_lib.escape(b)}</li>" for b in bullets)
    return f"""
    <div class="card {cls} anim-step" data-step="{step_idx}">
      <h3>{html_lib.escape(title)}</h3>
      <ul>{items}</ul>
    </div>"""


def build_html():
    slides_html = []
    overview_html = []
    total = len(SLIDES)

    for idx, s in enumerate(SLIDES, start=1):
        trans = s.get("transition", "fade")
        layout = s["layout"]
        body = ""

        if layout == "title_slide":
            metas = "".join(f"<p class='meta-line'>{html_lib.escape(m)}</p>" for m in s["meta"])
            body = f"""
            <div class="title-hero">
              <div class="badge anim-step" data-step="1">IIT JAMMU &bull; DEPT. OF MATHEMATICS &amp; COMPUTING</div>
              <h1>{html_lib.escape(s['title'])}</h1>
              <h2>{html_lib.escape(s['subtitle'])}</h2>
              <div class="meta-box anim-step" data-step="2">{metas}</div>
            </div>"""
        else:
            top_b = ""
            step = 1
            if "top_banner" in s:
                bt, bx = s["top_banner"]
                top_b = f"<div class='banner anim-step' data-step='{step}'><strong>{html_lib.escape(bt)}:</strong> {html_lib.escape(bx)}</div>"
                step += 1

            if layout in ("two_cards", "three_rows"):
                c1, c2 = s["cards"]
                content = f"<div class='grid-2'>{_render_card_html(*c1, step)}{_render_card_html(*c2, step+1)}</div>"
            elif layout == "two_stacked":
                c1, c2 = s["cards"]
                content = f"<div class='stack-2'>{_render_card_html(*c1, step)}{_render_card_html(*c2, step+1)}</div>"
            elif layout == "split_fig":
                lc = s["left_card"]
                content = f"""
                <div class='grid-2'>
                  {_render_card_html(*lc, step)}
                  <div class='fig-box anim-step' data-step='{step+1}'>
                    <img src='figures/{s['fig']}' alt='{html_lib.escape(s['title'])}'/>
                    <div class='caption'>{html_lib.escape(s['fig_cap'])}</div>
                  </div>
                </div>"""
            elif layout == "fig_slide":
                content = f"""
                <div class='fig-center anim-step' data-step='{step}'>
                  <img src='figures/{s['fig']}' alt='{html_lib.escape(s['title'])}'/>
                </div>
                <div class='caption-bar anim-step' data-step='{step+1}'>{html_lib.escape(s['fig_cap'])}</div>"""
            elif layout == "dual_figs":
                content = f"""
                <div class='grid-2'>
                  <div class='fig-box anim-step' data-step='{step}'>
                    <img src='figures/{s['fig1']}' alt='Fig 1'/>
                    <div class='caption'>{html_lib.escape(s['cap1'])}</div>
                  </div>
                  <div class='fig-box anim-step' data-step='{step+1}'>
                    <img src='figures/{s['fig2']}' alt='Fig 2'/>
                    <div class='caption'>{html_lib.escape(s['cap2'])}</div>
                  </div>
                </div>"""
            elif layout == "code_slide":
                content = f"""
                <div class='code-wrap anim-step' data-step='{step}'>
                  <div class='code-hdr'>{html_lib.escape(s['code_caption'])}</div>
                  <pre><code>{html_lib.escape(s['code'])}</code></pre>
                </div>"""
            elif layout == "code_plus_card":
                rc = s["right_card"]
                content = f"""
                <div class='grid-2'>
                  <div class='code-wrap anim-step' data-step='{step}'>
                    <div class='code-hdr'>{html_lib.escape(s['code_caption'])}</div>
                    <pre><code>{html_lib.escape(s['code'])}</code></pre>
                  </div>
                  {_render_card_html(*rc, step+1)}
                </div>"""
            elif layout == "table_slide":
                ths = "".join(f"<th>{html_lib.escape(h)}</th>" for h in s["headers"])
                trs = "".join(
                    "<tr>" + "".join(f"<td>{html_lib.escape(str(v))}</td>" for v in r) + "</tr>"
                    for r in s["rows"]
                )
                content = f"""
                <div class='tbl-wrap anim-step' data-step='{step}'>
                  <table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>
                </div>
                <div class='caption-bar anim-step' data-step='{step+1}'>{html_lib.escape(s['bottom_note'])}</div>"""
            elif layout == "split_table_fig":
                ths = "".join(f"<th>{html_lib.escape(h)}</th>" for h in s["headers"])
                trs = "".join(
                    "<tr>" + "".join(f"<td>{html_lib.escape(str(v))}</td>" for v in r) + "</tr>"
                    for r in s["rows"]
                )
                content = f"""
                <div class='grid-2'>
                  <div class='fig-box anim-step' data-step='{step}'><img src='figures/{s['fig']}' alt='Validation'/></div>
                  <div class='anim-step' data-step='{step+1}'>
                    <div class='tbl-wrap'><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>
                    <div class='caption-bar' style='margin-top:10px'>{html_lib.escape(s['bottom_note'])}</div>
                  </div>
                </div>"""
            body = f"""
            <div class="slide-hdr">
              <span class="sec-pill">{html_lib.escape(s['section'])}</span>
              <h2>{html_lib.escape(s['title'])}</h2>
              <span class="time-pill">{html_lib.escape(s['time'])}</span>
            </div>
            <div class="slide-body">{top_b}{content}</div>"""

        notes_attr = html_lib.escape(f"[{s['time']}] {s['notes']}")
        slides_html.append(
            f"<section class='slide trans-{trans}' data-index='{idx-1}' data-notes=\"{notes_attr}\">{body}</section>"
        )
        overview_html.append(
            f"<button class='ov-item' onclick='goToSlide({idx-1}); toggleOverview(false);'>"
            f"<span class='ov-num'>#{idx}</span> <span class='ov-title'>{html_lib.escape(s['title'])}</span></button>"
        )

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>B.Tech. Project Defense — Impatient M/M/1 Queues (45 Slides)</title>
<style>
  :root {{
    --navy: #142d5f;
    --teal: #0d9488;
    --bg: #0f172a;
    --surface: #f8fafc;
    --ink: #1e293b;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg); color: var(--ink); height: 100vh; overflow: hidden;
    display: flex; flex-direction: column;
  }}
  .stage {{ flex: 1; position: relative; display: flex; align-items: center; justify-content: center; padding: 14px; }}
  .slide {{
    position: absolute; width: min(96vw, 1280px); height: min(86vh, 720px);
    background: var(--surface); border-radius: 14px; box-shadow: 0 24px 60px rgba(0,0,0,.45);
    overflow: hidden; display: flex; flex-direction: column;
    opacity: 0; pointer-events: none; transform: translateY(18px) scale(0.985);
    transition: opacity .42s ease, transform .42s cubic-bezier(.22,1,.36,1);
  }}
  .slide.trans-push {{ transform: translateX(42px); }}
  .slide.trans-wipe {{ transform: scale(0.95); }}
  .slide.active {{ opacity: 1; pointer-events: auto; transform: translate(0,0) scale(1); }}
  .slide[data-index="0"] {{ background: linear-gradient(135deg, #0f244d 0%, #173775 70%, #0d6e66 100%); color: #fff; justify-content: center; padding: 48px 64px; }}
  .badge {{ display: inline-block; background: var(--teal); color: #fff; font-weight: 700; font-size: 13px; letter-spacing: .08em; padding: 6px 14px; border-radius: 999px; margin-bottom: 18px; }}
  .title-hero h1 {{ font-size: 36px; line-height: 1.18; margin-bottom: 12px; }}
  .title-hero h2 {{ font-size: 20px; font-weight: 400; color: #99f6e4; margin-bottom: 26px; }}
  .meta-box {{ background: rgba(255,255,255,.09); border-left: 4px solid #5eead4; padding: 16px 22px; border-radius: 8px; }}
  .meta-line {{ font-size: 15px; line-height: 1.55; color: #f1f5f9; }}
  .slide-hdr {{ background: var(--navy); color: #fff; padding: 13px 26px; border-bottom: 4px solid var(--teal); display: flex; align-items: center; gap: 14px; }}
  .slide-hdr h2 {{ font-size: 21px; flex: 1; font-weight: 700; }}
  .sec-pill, .time-pill {{ font-size: 11px; font-weight: 700; padding: 4px 10px; border-radius: 999px; background: rgba(255,255,255,.15); white-space: nowrap; }}
  .time-pill {{ background: var(--teal); }}
  .slide-body {{ padding: 16px 26px; flex: 1; display: flex; flex-direction: column; gap: 12px; overflow-y: auto; }}
  .banner {{ background: #e0f2fe; border-left: 5px solid var(--navy); padding: 10px 14px; border-radius: 6px; font-size: 13.5px; }}
  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; flex: 1; align-items: stretch; }}
  .stack-2 {{ display: flex; flex-direction: column; gap: 12px; flex: 1; }}
  .card {{ border-radius: 10px; padding: 14px 18px; border: 1px solid #cbd5e1; }}
  .card-blue {{ background: #eff6ff; border-top: 4px solid var(--navy); }}
  .card-teal {{ background: #ecfdf5; border-top: 4px solid var(--teal); }}
  .card h3 {{ font-size: 16px; color: var(--navy); margin-bottom: 8px; }}
  .card-teal h3 {{ color: #0f766e; }}
  .card ul {{ padding-left: 18px; display: flex; flex-direction: column; gap: 6px; font-size: 13.5px; line-height: 1.42; }}
  .fig-box, .fig-center {{ background: #fff; border: 1px solid #cbd5e1; border-radius: 10px; padding: 10px; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
  .fig-box img {{ max-width: 100%; max-height: 390px; object-fit: contain; }}
  .fig-center img {{ max-width: 94%; max-height: 455px; object-fit: contain; }}
  .caption, .caption-bar {{ margin-top: 8px; font-size: 13px; color: #0f172a; background: #e6fffa; border-left: 4px solid var(--teal); padding: 8px 12px; border-radius: 6px; width: 100%; }}
  .code-wrap {{ background: #0f172a; color: #e2e8f0; border-radius: 10px; border: 1px solid var(--teal); overflow: hidden; display: flex; flex-direction: column; }}
  .code-hdr {{ background: #1e293b; color: #5eead4; font-family: monospace; font-size: 12px; font-weight: 700; padding: 8px 14px; border-bottom: 1px solid #334155; }}
  pre {{ padding: 12px 16px; font-family: "JetBrains Mono", Consolas, monospace; font-size: 12.2px; line-height: 1.45; overflow-x: auto; }}
  .tbl-wrap {{ background: #fff; border-radius: 8px; border: 1px solid #cbd5e1; overflow: auto; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 12.5px; }}
  th {{ background: var(--navy); color: #fff; padding: 8px 10px; text-align: left; }}
  td {{ padding: 6.5px 10px; border-bottom: 1px solid #e2e8f0; }}
  tr:nth-child(even) td {{ background: #f8fafc; }}
  .anim-step {{ opacity: 0.14; transform: translateY(10px); transition: opacity .35s ease, transform .35s ease; }}
  .anim-step.revealed {{ opacity: 1; transform: translateY(0); }}
  .controls {{ height: 46px; background: #020617; color: #e2e8f0; display: flex; align-items: center; justify-content: space-between; padding: 0 20px; font-size: 13px; }}
  .controls button {{ background: #1e293b; color: #fff; border: 1px solid #334155; padding: 5px 12px; border-radius: 6px; cursor: pointer; margin-right: 6px; }}
  .controls button:hover {{ background: var(--teal); border-color: var(--teal); }}
  .progress {{ height: 3px; background: var(--teal); width: 0%; transition: width .3s ease; }}
  #notesPanel {{ display: none; position: fixed; bottom: 54px; right: 20px; width: 460px; max-height: 220px; overflow-y: auto; background: rgba(15,23,42,.96); color: #f8fafc; border: 1px solid var(--teal); border-radius: 10px; padding: 14px; font-size: 13px; line-height: 1.45; z-index: 30; }}
  #overviewModal {{ display: none; position: fixed; inset: 0; background: rgba(2,6,23,.92); z-index: 40; padding: 28px; overflow-y: auto; }}
  .ov-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 10px; max-width: 1280px; margin: 16px auto; }}
  .ov-item {{ background: #1e293b; color: #fff; border: 1px solid #334155; padding: 10px; border-radius: 8px; text-align: left; cursor: pointer; font-size: 12.5px; }}
  .ov-item:hover {{ border-color: var(--teal); background: #0f2942; }}
  .ov-num {{ color: #5eead4; font-weight: 700; }}
</style>
</head>
<body>
<div class="progress" id="prog"></div>
<div class="stage">{''.join(slides_html)}</div>
<div id="notesPanel"><strong>Presenter Script:</strong><div id="notesText" style="margin-top:6px"></div></div>
<div id="overviewModal">
  <div style="display:flex;justify-content:space-between;align-items:center;max-width:1280px;margin:0 auto;color:#fff;">
    <h3>All 45 Defense Slides — Click Any Slide</h3>
    <button onclick="toggleOverview(false)" style="padding:6px 14px;border-radius:6px;cursor:pointer;">Close (O)</button>
  </div>
  <div class="ov-grid">{''.join(overview_html)}</div>
</div>
<div class="controls">
  <div>
    <button onclick="prev()">&larr; Prev</button>
    <button onclick="next()">Next / Animate &rarr;</button>
    <button onclick="toggleNotes()">Notes (S)</button>
    <button onclick="toggleOverview()">Grid (O)</button>
    <button onclick="toggleFS()">Fullscreen (F)</button>
  </div>
  <div id="counter">Slide 1 / {total} &bull; Arrows / Space to advance</div>
</div>
<script>
  const slides = [...document.querySelectorAll('.slide')];
  let cur = 0, step = 0;
  function render() {{
    slides.forEach((el, i) => el.classList.toggle('active', i === cur));
    const steps = [...slides[cur].querySelectorAll('.anim-step')];
    steps.forEach((st, j) => st.classList.toggle('revealed', j < step));
    document.getElementById('counter').textContent = `Slide ${{cur+1}} / ${{slides.length}}  (Step ${{Math.min(step, steps.length)}}/${{steps.length}})`;
    document.getElementById('prog').style.width = `${{((cur+1)/slides.length)*100}}%`;
    document.getElementById('notesText').textContent = slides[cur].dataset.notes || '';
  }}
  function next() {{
    const steps = slides[cur].querySelectorAll('.anim-step').length;
    if (step < steps) {{ step++; render(); return; }}
    if (cur < slides.length - 1) {{ cur++; step = 1; render(); }}
  }}
  function prev() {{
    if (step > 1) {{ step--; render(); return; }}
    if (cur > 0) {{ cur--; step = slides[cur].querySelectorAll('.anim-step').length; render(); }}
  }}
  function goToSlide(i) {{ cur = i; step = slides[cur].querySelectorAll('.anim-step').length; render(); }}
  function toggleNotes() {{
    const p = document.getElementById('notesPanel');
    p.style.display = p.style.display === 'block' ? 'none' : 'block';
  }}
  function toggleOverview(force) {{
    const m = document.getElementById('overviewModal');
    m.style.display = (force !== undefined ? force : m.style.display !== 'block') ? 'block' : 'none';
  }}
  function toggleFS() {{
    if (!document.fullscreenElement) document.documentElement.requestFullscreen();
    else document.exitFullscreen();
  }}
  document.addEventListener('keydown', e => {{
    if (['ArrowRight', ' ', 'PageDown'].includes(e.key)) {{ e.preventDefault(); next(); }}
    else if (['ArrowLeft', 'PageUp'].includes(e.key)) {{ e.preventDefault(); prev(); }}
    else if (e.key.toLowerCase() === 's') toggleNotes();
    else if (e.key.toLowerCase() === 'o') toggleOverview();
    else if (e.key.toLowerCase() === 'f') toggleFS();
  }});
  goToSlide(0); step = 1; render();
</script>
</body>
</html>"""

    out_html = os.path.join(PRES_DIR, "slides.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved animated HTML5 presentation ({len(SLIDES)} slides): {out_html}")


if __name__ == "__main__":
    assert len(SLIDES) == 45, f"Expected 45 slides, found {len(SLIDES)}"
    build_pptx()
    build_html()
