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
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, os.path.dirname(__file__))
from queue_simulator import sample_stationary_queue, extract_features_from_sequence
from estimators import mle_estimator, bayes_gamma, bayes_jeffreys, bayes_inverted_beta, get_ml_models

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


def compute_bayesian_mle_ci_bounds(num_reps: int = 5000, seed: int = 42):
    """
    Computes exact mean 95% CI/CrI lower and upper bounds [ci_lower_mean, ci_upper_mean]
    for Paper Tables 2-9 (MLE, Gamma, Jeffreys, Inverted Beta).
    """
    rows = []
    for rho in [0.2, 0.5]:
        sample_sizes = [10] if rho == 0.5 else [10, 20, 50, 100, 200]
        for n in sample_sizes:
            samples = sample_stationary_queue(rho=rho, sample_size=n, num_replications=num_reps, seed=seed)

            # MLE (n=10 for Tables 2 & 3)
            if n == 10:
                mle_est = mle_estimator(samples)
                mle_se = np.sqrt(np.maximum(1e-6, mle_est / n))
                rows.append({
                    'rho': rho, 'n': n, 'prior': 'MLE', 'loss': 'N/A',
                    'ci_lower': float(np.mean(mle_est - 1.96 * mle_se)),
                    'ci_upper': float(np.mean(mle_est + 1.96 * mle_se))
                })

            # InvBeta configs
            sub_samples = samples[:min(500, num_reps)]
            ib_list = [(0.5, 0.5), (1.0, 1.0), (2.0, 2.0), (3.0, 3.0), (5.0, 5.0)] if n == 10 else [(2.0, 2.0), (2.0, 1.0), (1.0, 2.0), (1.0, 1.0)]
            if rho == 0.2 and n == 10:
                ib_list = [(0.5, 0.5), (1.0, 1.0), (2.0, 2.0), (3.0, 3.0), (5.0, 5.0), (2.0, 1.0), (1.0, 2.0)]
            for (a, b) in ib_list:
                losses = ['SELF'] if rho == 0.5 or (a, b) in [(0.5, 0.5), (3.0, 3.0), (5.0, 5.0)] else ['SELF', 'PLF']
                for loss in losses:
                    _, ci_l, ci_u = bayes_inverted_beta(sub_samples, a=a, b=b, loss=loss)
                    rows.append({
                        'rho': rho, 'n': n, 'prior': f'InvBeta({a},{b})', 'loss': loss,
                        'ci_lower': float(np.mean(ci_l)),
                        'ci_upper': float(np.mean(ci_u))
                    })

            if rho == 0.2:
                for (a, b) in [(0.4, 0.4), (0.4, 1.0), (1.0, 0.4), (1.0, 1.0)]:
                    for loss in ['SELF', 'PLF']:
                        _, ci_l, ci_u = bayes_gamma(samples, a=a, b=b, loss=loss)
                        rows.append({
                            'rho': rho, 'n': n, 'prior': f'Gamma({a},{b})', 'loss': loss,
                            'ci_lower': float(np.mean(ci_l)),
                            'ci_upper': float(np.mean(ci_u))
                        })
                for loss in ['SELF', 'PLF']:
                    _, ci_l, ci_u = bayes_jeffreys(samples, loss=loss)
                    rows.append({
                        'rho': rho, 'n': n, 'prior': 'Jeffreys', 'loss': loss,
                        'ci_lower': float(np.mean(ci_l)),
                        'ci_upper': float(np.mean(ci_u))
                    })

    df_ci = pd.DataFrame(rows)
    out_path = os.path.join(RESULTS_DIR, 'appendix_ci_bounds.csv')
    df_ci.to_csv(out_path, index=False)
    print(f"Saved {out_path}")
    return df_ci


def _bootstrap_mse_ci(sq_errors: np.ndarray, n_boot: int = 1000, seed: int = 42):
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(sq_errors), size=(n_boot, len(sq_errors)))
    boot_means = np.mean(sq_errors[idx], axis=1)
    return float(np.percentile(boot_means, 2.5)), float(np.percentile(boot_means, 97.5))


def compute_ml_bootstrap_ci(num_samples_per_cond: int = 2000, seed: int = 42):
    """
    Computes exact 95% bootstrap confidence intervals for held-out MSEs
    matching Experiment 2 (Paper Tables 10 & 11).
    """
    rhos = [0.2, 0.5, 0.8]
    sample_sizes = [10, 20, 50, 100, 200]
    X_list, y_list, meta_list = [], [], []
    rng = np.random.default_rng(seed)
    for rho in rhos:
        for n in sample_sizes:
            seqs = rng.poisson(lam=rho, size=(num_samples_per_cond, n))
            for i in range(num_samples_per_cond):
                X_list.append(extract_features_from_sequence(seqs[i]))
                y_list.append(rho)
                meta_list.append((rho, n))
    X, y, meta = np.array(X_list), np.array(y_list), np.array(meta_list)

    X_train_val, X_test, y_train_val, y_test, _, meta_test = train_test_split(
        X, y, meta, test_size=0.15, random_state=seed, stratify=meta[:, 0]
    )
    X_train, _, y_train, _ = train_test_split(
        X_train_val, y_train_val, test_size=0.1765, random_state=seed
    )
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    models = get_ml_models()
    for name, model in models.items():
        model.fit(X_train_scaled if name in ['Linear Regression', 'Neural Network'] else X_train, y_train)

    rows = []
    # 1. Per (rho, n) for Table 11 (n=10, 200) and aggregate over all n for Table 10
    for rho_target in [0.5, 0.8]:
        agg_sq = {m: [] for m in list(models.keys()) + ['MLE (Reference)', 'Bayesian Gamma SELF (Reference)']}
        for n_target in [10, 20, 50, 100, 200]:
            mask = (meta_test[:, 0] == rho_target) & (meta_test[:, 1] == n_target)
            X_sub, X_sub_s, y_sub = X_test[mask], X_test_scaled[mask], y_test[mask]
            for name, model in models.items():
                preds = model.predict(X_sub_s if name in ['Linear Regression', 'Neural Network'] else X_sub)
                sq = (y_sub - preds) ** 2
                agg_sq[name].append(sq)
                if n_target in [10, 200]:
                    lo, hi = _bootstrap_mse_ci(sq, seed=seed)
                    rows.append({'scope': f'n={n_target}', 'rho': rho_target, 'model': name, 'mse': float(np.mean(sq)), 'ci_low': lo, 'ci_high': hi})

            sq_mle = (y_sub - X_sub[:, 0]) ** 2
            agg_sq['MLE (Reference)'].append(sq_mle)
            bayes_preds = (1.0 + X_sub[:, 0] * n_target) / (1.0 + n_target)
            sq_bayes = (y_sub - bayes_preds) ** 2
            agg_sq['Bayesian Gamma SELF (Reference)'].append(sq_bayes)
            if n_target in [10, 200]:
                lo_m, hi_m = _bootstrap_mse_ci(sq_mle, seed=seed)
                lo_b, hi_b = _bootstrap_mse_ci(sq_bayes, seed=seed)
                rows.append({'scope': f'n={n_target}', 'rho': rho_target, 'model': 'MLE (Reference)', 'mse': float(np.mean(sq_mle)), 'ci_low': lo_m, 'ci_high': hi_m})
                rows.append({'scope': f'n={n_target}', 'rho': rho_target, 'model': 'Bayesian Gamma SELF (Reference)', 'mse': float(np.mean(sq_bayes)), 'ci_low': lo_b, 'ci_high': hi_b})

        for name, sq_parts in agg_sq.items():
            sq_all = np.concatenate(sq_parts)
            lo, hi = _bootstrap_mse_ci(sq_all, seed=seed)
            rows.append({'scope': 'aggregate', 'rho': rho_target, 'model': name, 'mse': float(np.mean(sq_all)), 'ci_low': lo, 'ci_high': hi})

    df_ml_ci = pd.DataFrame(rows)
    out_path = os.path.join(RESULTS_DIR, 'appendix_ml_bootstrap_ci.csv')
    df_ml_ci.to_csv(out_path, index=False)
    print(f"Saved {out_path}")
    return df_ml_ci


if __name__ == '__main__':
    df = run_appendix_extra_priors()
    df_ci = compute_bayesian_mle_ci_bounds()
    df_ml_ci = compute_ml_bootstrap_ci()
    print(df_ml_ci.to_string(index=False))
