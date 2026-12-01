"""
Independent Validation of MM1BalkingDiscreteEventSimulator against Analytical Poisson(rho).

Runs the continuous-time physical next-event simulator (without invoking rng.poisson)
across rho in {0.2, 0.5, 0.8} to verify:
  1. Time-averaged state occupancy probabilities match exact Poisson(rho) PMF.
  2. Empirical mean, variance, idle probability P_0, and physical balking fraction
     match analytical equilibrium predictions.
  3. Widely spaced steady-state epochs extracted from physical DES trajectories
     pass Chi-square goodness-of-fit against Poisson(rho) with near-zero lag-1 correlation,
     validating fast i.i.d. sampling via sample_stationary_queue in src/experiments.py.
"""

import os
from math import exp, factorial
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import chisquare

from queue_simulator import MM1BalkingDiscreteEventSimulator

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RESULTS_DIR = os.path.join(PROJECT_ROOT, 'results')
DES_FIG_PATH = os.path.join(PROJECT_ROOT, 'presentation', 'figs_color', 'fig_des_poisson_match.png')


def _poisson_pmf(rho: float, states: np.ndarray) -> np.ndarray:
    return np.array([exp(-rho) * (rho ** int(k)) / factorial(int(k)) for k in states])


def validate_single_rho(
    rho: float,
    mu: float = 1.0,
    max_events: int = 250000,
    warmup_events: int = 10000,
    seed: int = 42,
    sample_spacing: float = 20.0,
) -> dict:
    """Run DES validation for a single nominal traffic intensity rho."""
    sim = MM1BalkingDiscreteEventSimulator(lam=rho * mu, mu=mu, seed=seed)
    res = sim.run_simulation(max_events=max_events, warmup_events=warmup_events)

    t = res['times']
    s = res['states']
    dt = np.diff(t)
    st = s[:-1]
    total_time = float(dt.sum())

    max_state = int(st.max())
    n_states = max(max_state + 1, 7)
    grid = np.arange(n_states)

    p_emp = np.array([dt[st == k].sum() / total_time for k in grid])
    p_th = _poisson_pmf(rho, grid)

    mean_l = float(np.sum(st * dt) / total_time)
    var_l = float(np.sum(((st - mean_l) ** 2) * dt) / total_time)

    balk_emp = float(res['balk_fraction'])
    balk_th = float(1.0 - (1.0 - exp(-rho)) / rho)

    # Extract widely spaced steady-state samples strictly from the physical DES timeline
    t_grid = np.arange(0.0, t[-1] - 1e-9, sample_spacing)
    idx = np.clip(np.searchsorted(t, t_grid, side='right') - 1, 0, len(s) - 1)
    spaced_samples = s[idx]
    lag1_corr = float(np.corrcoef(spaced_samples[:-1], spaced_samples[1:])[0, 1])

    # Chi-square goodness-of-fit on grouped tail bins (expected count >= 5)
    n_spaced = len(spaced_samples)
    tail_k = 3 if rho == 0.2 else (4 if rho == 0.5 else 5)
    obs_counts = [int(np.sum(spaced_samples == k)) for k in range(tail_k)]
    obs_counts.append(int(np.sum(spaced_samples >= tail_k)))

    exp_probs = list(_poisson_pmf(rho, np.arange(tail_k)))
    exp_probs.append(1.0 - sum(exp_probs))
    exp_counts = [p * n_spaced for p in exp_probs]
    chi2_stat, chi2_pval = chisquare(f_obs=obs_counts, f_exp=exp_counts)

    return {
        'rho': rho,
        'lam': rho * mu,
        'mu': mu,
        'post_warmup_events': max_events - warmup_events,
        'emp_P0': float(p_emp[0]),
        'theo_P0': float(p_th[0]),
        'emp_mean_L': mean_l,
        'theo_mean_L': rho,
        'emp_var': var_l,
        'theo_var': rho,
        'emp_balk_pct': 100.0 * balk_emp,
        'theo_balk_pct': 100.0 * balk_th,
        'max_pmf_abs_err': float(np.max(np.abs(p_emp - p_th))),
        'tv_distance': float(0.5 * np.sum(np.abs(p_emp - p_th))),
        'spaced_samples': n_spaced,
        'spaced_lag1_corr': lag1_corr,
        'chi2_stat': float(chi2_stat),
        'chi2_pvalue': float(chi2_pval),
        'p_emp_vec': p_emp,
        'p_th_vec': p_th,
    }


def plot_des_verification(res_08: dict, output_path: str) -> None:
    """Save clean grouped bar + envelope plot for rho = 0.8 physical DES vs Poisson(0.8)."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')

    k = np.arange(7)
    p_emp = res_08['p_emp_vec'][:7]
    p_th = res_08['p_th_vec'][:7]
    width = 0.36

    fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=300)
    ax.bar(k - width / 2, p_emp, width=width, color='#1f77b4', edgecolor='#222222', linewidth=0.7,
           label=r'DES Time-Averaged Occupancy ($\hat{P}_n$)')
    ax.bar(k + width / 2, p_th, width=width, color='#ff7f0e', edgecolor='#222222', linewidth=0.7,
           label=r'Analytical Poisson($\rho = 0.8$) PMF ($P_n$)')
    ax.plot(k + width / 2, p_th, color='#d62728', marker='D', markersize=5.5, linewidth=1.6, alpha=0.85,
            label=r'Theoretical Envelope $e^{-0.8}(0.8)^n / n!$')

    for i in range(5):
        ax.text(k[i] - width / 2, p_emp[i] + 0.012, f'{p_emp[i]:.3f}', ha='center', va='bottom',
                fontsize=8.5, fontweight='bold', color='#1f77b4')
        ax.text(k[i] + width / 2, p_th[i] + 0.012, f'{p_th[i]:.3f}', ha='center', va='bottom',
                fontsize=8.5, fontweight='bold', color='#cc5500')

    ax.set_title(r'Empirical DES Occupancy vs. Theoretical Poisson($\rho = 0.8$) Distribution',
                 fontsize=12.5, fontweight='bold', pad=10)
    ax.set_xlabel('System Occupancy State $n$ (Customers in System)', fontsize=11, fontweight='bold')
    ax.set_ylabel(r'Steady-State Probability $P_n$', fontsize=11, fontweight='bold')
    ax.set_xticks(k)
    ax.set_ylim(0, 0.54)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.legend(frameon=True, facecolor='white', framealpha=0.95, loc='upper right', fontsize=9.5)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close(fig)


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    summary_rows = []
    res_map = {}

    print("=" * 72)
    print("Physical Discrete-Event Simulator Validation (No Poisson Shortcuts)")
    print("=" * 72)
    for rho in [0.2, 0.5, 0.8]:
        out = validate_single_rho(rho=rho)
        res_map[rho] = out
        row = {k: v for k, v in out.items() if not k.endswith('_vec')}
        summary_rows.append(row)
        print(
            f"rho={rho:.1f} | P0={out['emp_P0']:.4f} (th {out['theo_P0']:.4f}) | "
            f"L={out['emp_mean_L']:.4f} (var {out['emp_var']:.4f}) | "
            f"Balk={out['emp_balk_pct']:.2f}% (th {out['theo_balk_pct']:.2f}%) | "
            f"max|dP|={out['max_pmf_abs_err']:.5f} | "
            f"lag1={out['spaced_lag1_corr']:+.4f} | chi2 p={out['chi2_pvalue']:.3f}"
        )

    df = pd.DataFrame(summary_rows)
    csv_path = os.path.join(RESULTS_DIR, 'des_validation_summary.csv')
    df.to_csv(csv_path, index=False)
    plot_des_verification(res_map[0.8], DES_FIG_PATH)
    print(f"\nSaved validation summary to: {csv_path}")
    print(f"Regenerated DES figure at:   {DES_FIG_PATH}")


if __name__ == '__main__':
    main()
