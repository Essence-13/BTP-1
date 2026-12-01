#!/usr/bin/env python3
"""
Demo 1: Prove Physical DES Queue Converges to Analytical Poisson(rho) Without Poisson Shortcuts.

Usage:
  ./venv/bin/python demo/demo_1_des_vs_poisson.py
  ./venv/bin/python demo/demo_1_des_vs_poisson.py --rho 0.8
  ./venv/bin/python demo/demo_1_des_vs_poisson.py --rho 1.5   # Even overloaded rho > 1 stabilizes!
"""

import argparse
import os
import sys
from math import exp, factorial
import numpy as np
from scipy.stats import chisquare

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from queue_simulator import MM1BalkingDiscreteEventSimulator
from validate_des import validate_single_rho


def run_custom_rho_demo(rho: float, max_events: int = 250000, warmup: int = 10000, seed: int = 42):
    """Run physical DES check for any custom rho without writing files."""
    mu = 1.0
    sim = MM1BalkingDiscreteEventSimulator(lam=rho * mu, mu=mu, seed=seed)
    res = sim.run_simulation(max_events=max_events, warmup_events=warmup)

    t, s = res['times'], res['states']
    dt = np.diff(t)
    st = s[:-1]
    total_t = float(dt.sum())

    max_k = min(max(int(st.max()) + 1, 7), 15)
    grid = np.arange(max_k)
    p_emp = np.array([dt[st == k].sum() / total_t for k in grid])
    p_th = np.array([exp(-rho) * (rho ** int(k)) / factorial(int(k)) for k in grid])

    mean_l = float(np.sum(st * dt) / total_t)
    var_l = float(np.sum(((st - mean_l) ** 2) * dt) / total_t)
    balk_th = 100.0 * (1.0 - (1.0 - exp(-rho)) / rho)

    tg = np.arange(0.0, t[-1] - 1e-9, 20.0)
    idx = np.clip(np.searchsorted(t, tg, side='right') - 1, 0, len(s) - 1)
    spaced = s[idx]
    lag1 = float(np.corrcoef(spaced[:-1], spaced[1:])[0, 1])

    # Adaptive chi-square grouping so every expected bin count >= 5
    exp_probs_all = [exp(-rho) * (rho ** k) / factorial(k) for k in range(max_k)]
    tail_k = max(k for k in range(2, max_k) if exp_probs_all[k] * len(spaced) >= 5.0)
    obs = [int(np.sum(spaced == k)) for k in range(tail_k)] + [int(np.sum(spaced >= tail_k))]
    ep = [exp_probs_all[k] for k in range(tail_k)]
    ep.append(1.0 - sum(ep))
    _, pval = chisquare(f_obs=obs, f_exp=[p * len(spaced) for p in ep])

    print("=" * 72)
    print(f"Live Physical DES Validation (rho = {rho}, mu = {mu}, {max_events - warmup:,} post-warmup events)")
    print("=" * 72)
    print(f"{'State n':>8} | {'DES Time Fraction':>18} | {'Exact Poisson(rho)':>18} | {'|Diff|':>10}")
    print("-" * 64)
    for k in range(min(7, max_k)):
        print(f"{k:>8d} | {p_emp[k]:>18.5f} | {p_th[k]:>18.5f} | {abs(p_emp[k] - p_th[k]):>10.5f}")
    print("-" * 64)
    print(f"Empty-queue P0 : {p_emp[0]:.4f} (exact {exp(-rho):.4f})")
    print(f"Mean length L  : {mean_l:.4f} (exact {rho:.4f}) | Variance : {var_l:.4f} (exact {rho:.4f})")
    print(f"Balking rate   : {100.0 * res['balk_fraction']:.2f}% (exact {balk_th:.2f}%)")
    print(f"Max PMF error  : {np.max(np.abs(p_emp - p_th)):.5f}")
    print(f"Spaced lag-1   : {lag1:+.4f} | Chi-square GOF p-value = {pval:.3f} (N={len(spaced):,})")


def main():
    parser = argparse.ArgumentParser(description="Live Physical DES vs Poisson Validation Demo")
    parser.add_argument("--rho", type=float, default=None, help="Single traffic intensity (e.g., 0.8 or 1.5)")
    args = parser.parse_args()

    if args.rho is not None:
        run_custom_rho_demo(args.rho)
        return

    print("=" * 76)
    print("Physical Discrete-Event Simulator Check Across Benchmark Grid {0.2, 0.5, 0.8}")
    print("(Zero rng.poisson calls; read-only live verification)")
    print("=" * 76)
    for rho in [0.2, 0.5, 0.8]:
        out = validate_single_rho(rho=rho)
        print(
            f"rho={rho:.1f} | P0={out['emp_P0']:.4f} (th {out['theo_P0']:.4f}) | "
            f"L={out['emp_mean_L']:.4f} (var {out['emp_var']:.4f}) | "
            f"Balk={out['emp_balk_pct']:.2f}% (th {out['theo_balk_pct']:.2f}%) | "
            f"max|dP|={out['max_pmf_abs_err']:.5f} | lag1={out['spaced_lag1_corr']:+.4f} | chi2 p={out['chi2_pvalue']:.3f}"
        )


if __name__ == "__main__":
    main()
