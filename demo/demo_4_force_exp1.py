#!/usr/bin/env python3
"""
Demo 4: Force Fresh Run of Experiment 1 (Classical MLE vs. Bayesian Priors).

Bypasses the cached-CSV guard in src/experiments.py __main__ so Experiment 1
re-executes cleanly across all 15 (rho, n) grid cells when requested live.

Usage:
  ./venv/bin/python demo/demo_4_force_exp1.py           # Full 5,000 reps (~35s, overwrites CSV)
  ./venv/bin/python demo/demo_4_force_exp1.py --reps 500
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from experiments import run_experiment_1_classical_bayesian


def main():
    parser = argparse.ArgumentParser(description="Force fresh Experiment 1 Monte Carlo evaluation")
    parser.add_argument("--reps", type=int, default=5000, help="Monte Carlo replications per cell (default: 5000)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed (default: 42)")
    args = parser.parse_args()
    run_experiment_1_classical_bayesian(num_reps=args.reps, seed=args.seed)


if __name__ == "__main__":
    main()
