"""
Appendix Supplementary Simulation Script.
Generates exact simulation metrics for Paper Table prior hyperparameters not already cached
in results/experiment1_classical_bayesian.csv:
  - InvBeta(0.5, 0.5), InvBeta(3.0, 3.0), InvBeta(5.0, 5.0) at n=10 for rho in {0.2, 0.5} (Paper Tables 2 & 3)
  - InvBeta(2.0, 1.0) at rho=0.2 across n in {10, 20, 50, 100, 200} under SELF and PLF (Paper Tables 4 & 7)

Reuses the exact core simulator and estimator functions from src/queue_simulator.py and src/estimators.py.
Outputs results/appendix_extra_priors.csv.
"""

import os
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from queue_simulator import sample_stationary_queue
from estimators import bayes_inverted_beta

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RESULTS_DIR = os.path.join(PROJECT_ROOT, 'results')


def run_appendix_extra_priors(num_reps: int = 500, seed: int = 42):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    records = []

    # 1. Extra Inverted Beta prior hyperparameters for Paper Tables 2 & 3 (n=10, rho=0.2 and 0.5)
    for rho in [0.2, 0.5]:
        samples = sample_stationary_queue(rho=rho, sample_size=10, num_replications=num_reps, seed=seed)
        for (a, b) in [(0.5, 0.5), (3.0, 3.0), (5.0, 5.0)]:
            print(f"Evaluating InvBeta({a},{b}) SELF at rho={rho}, n=10...")
            est, ci_l, ci_u = bayes_inverted_beta(samples, a=a, b=b, loss='SELF')
            records.append({
                'rho': rho,
                'sample_size': 10,
                'method': f'Bayes InvBeta({a},{b})',
                'prior': f'InvBeta({a},{b})',
                'loss': 'SELF',
                'estimate': float(np.mean(est)),
                'mse': float(np.mean((est - rho) ** 2)),
                'bias': float(np.mean(est) - rho),
                'variance': float(np.var(est)),
                'ci_width': float(np.mean(ci_u - ci_l)),
                'coverage_prob': float(np.mean((rho >= ci_l) & (rho <= ci_u)))
            })

    # 2. InvBeta(2.0, 1.0) across all sample sizes at rho=0.2 under SELF and PLF (Paper Tables 4 & 7)
    for n in [10, 20, 50, 100, 200]:
        samples = sample_stationary_queue(rho=0.2, sample_size=n, num_replications=num_reps, seed=seed)
        for loss in ['SELF', 'PLF']:
            print(f"Evaluating InvBeta(2.0,1.0) {loss} at rho=0.2, n={n}...")
            est, ci_l, ci_u = bayes_inverted_beta(samples, a=2.0, b=1.0, loss=loss)
            records.append({
                'rho': 0.2,
                'sample_size': n,
                'method': 'Bayes InvBeta(2.0,1.0)',
                'prior': 'InvBeta(2.0,1.0)',
                'loss': loss,
                'estimate': float(np.mean(est)),
                'mse': float(np.mean((est - 0.2) ** 2)),
                'bias': float(np.mean(est) - 0.2),
                'variance': float(np.var(est)),
                'ci_width': float(np.mean(ci_u - ci_l)),
                'coverage_prob': float(np.mean((0.2 >= ci_l) & (0.2 <= ci_u)))
            })

    df = pd.DataFrame(records)
    out_path = os.path.join(RESULTS_DIR, 'appendix_extra_priors.csv')
    df.to_csv(out_path, index=False)
    print(f"Saved {out_path}")
    return df


if __name__ == '__main__':
    df = run_appendix_extra_priors()
    print(df.to_string(index=False))
