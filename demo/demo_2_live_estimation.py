#!/usr/bin/env python3
"""
Demo 2: Live Single-Run Classical MLE & Bayesian Estimation on Physical DES Queue Snapshots.

Usage:
  ./venv/bin/python demo/demo_2_live_estimation.py
  ./venv/bin/python demo/demo_2_live_estimation.py --rho 0.8 --n 50 --seed 7
"""

import argparse
import os
import sys
import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from queue_simulator import MM1BalkingDiscreteEventSimulator
from estimators import mle_estimator, bayes_gamma, bayes_jeffreys, bayes_inverted_beta


def main():
    parser = argparse.ArgumentParser(description="Live Classical + Bayesian Estimation Demo")
    parser.add_argument("--rho", type=float, default=0.5, help="True latent traffic intensity rho")
    parser.add_argument("--n", type=int, default=50, help="Number of spaced steady-state snapshots")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    args = parser.parse_args()

    # 1. Generate physical queue trajectory via DES (arrival rate = rho * mu, mu = 1.0)
    sim = MM1BalkingDiscreteEventSimulator(lam=args.rho, mu=1.0, seed=args.seed)
    res = sim.run_simulation(max_events=25000, warmup_events=5000)

    # 2. Sample at fixed clock intervals (dt=20.0) for uniform-time steady-state snapshots
    tg = np.arange(0.0, res['times'][-1] - 1e-9, 20.0)
    idx = np.clip(np.searchsorted(res['times'], tg, side='right') - 1, 0, len(res['states']) - 1)
    all_snaps = res['states'][idx]
    sample = all_snaps[:args.n]
    n_used = len(sample)

    print("=" * 74)
    print(f"Live DES Telemetry -> Parameter Estimation (True rho = {args.rho}, n = {n_used} snapshots)")
    print("=" * 74)
    print(f"DES balking fraction : {100.0 * res['balk_fraction']:.2f}% | Sample occupancy mean = {np.mean(sample):.4f}")
    print(f"First 20 observations: {sample[:20].tolist()}")
    print("-" * 74)
    print(f"{'Estimator':<28} | {'Point Est.':>10} | {'Abs Err':>9} | {'95% CI / Credible Int.':>22}")
    print("-" * 74)

    mle_val = float(mle_estimator(sample))
    mle_se = float(np.sqrt(max(1e-6, mle_val / n_used)))
    print(f"{'Classical MLE (x_bar)':<28} | {mle_val:>10.4f} | {abs(mle_val - args.rho):>9.4f} | [{mle_val - 1.96*mle_se:.4f}, {mle_val + 1.96*mle_se:.4f}]")

    rows = [
        ("Bayes Gamma(1,1) SELF", *bayes_gamma(sample, a=1.0, b=1.0, loss='SELF')),
        ("Bayes Gamma(1,1) PLF", *bayes_gamma(sample, a=1.0, b=1.0, loss='PLF')),
        ("Bayes Jeffreys SELF", *bayes_jeffreys(sample, loss='SELF')),
        ("Bayes Jeffreys PLF", *bayes_jeffreys(sample, loss='PLF')),
        ("Bayes InvBeta(2,2) SELF", *bayes_inverted_beta(sample, a=2.0, b=2.0, loss='SELF')),
        ("Bayes InvBeta(2,2) PLF", *bayes_inverted_beta(sample, a=2.0, b=2.0, loss='PLF')),
    ]
    for label, est, lo, hi in rows:
        est, lo, hi = float(est), float(lo), float(hi)
        print(f"{label:<28} | {est:>10.4f} | {abs(est - args.rho):>9.4f} | [{lo:.4f}, {hi:.4f}]")


if __name__ == "__main__":
    main()
