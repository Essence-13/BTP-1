#!/usr/bin/env python3
"""
Demo 3: Live Off-Grid Generalization (rho in {0.35, 0.65}) & Noise-Corrected MLE Baseline.

Trains all 4 ML models on the grid rho in {0.2, 0.5, 0.8} using the exact pipeline from
src/experiments.py, then demonstrates:
  Part A: Unseen off-grid rho (0.35, 0.65) where MLE beats Random Forest by 3.5-6x at n=200.
  Part B: Additive Poisson noise (lam_noise in {0.1, 0.3, 0.5}) showing ML boundary saturation
          vs. noise-corrected MLE = max(0, x_bar - lam_noise).

Usage:
  ./venv/bin/python demo/demo_3_offgrid_and_noise.py
"""

import os
import sys
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from queue_simulator import extract_features_from_sequence
from estimators import get_ml_models


def train_grid_models(seed: int = 42):
    """Train LR, DT, RF, MLP on rho in {0.2, 0.5, 0.8} with exact 70/15/15 split."""
    rng = np.random.default_rng(seed)
    X_list, y_list, meta_list = [], [], []
    for rho in [0.2, 0.5, 0.8]:
        for n in [10, 20, 50, 100, 200]:
            seqs = rng.poisson(lam=rho, size=(2000, n))
            for i in range(2000):
                X_list.append(extract_features_from_sequence(seqs[i]))
                y_list.append(rho)
                meta_list.append((rho, n))

    X, y, meta = np.array(X_list), np.array(y_list), np.array(meta_list)
    X_tv, _, y_tv, _ = train_test_split(X, y, test_size=0.15, random_state=seed, stratify=meta[:, 0])
    X_tr, _, y_tr, _ = train_test_split(X_tv, y_tv, test_size=0.1765, random_state=seed)

    scaler = StandardScaler().fit(X_tr)
    X_tr_s = scaler.transform(X_tr)
    models = get_ml_models()
    for name, model in models.items():
        model.fit(X_tr_s if name in ['Linear Regression', 'Neural Network'] else X_tr, y_tr)
    return models, scaler


def main():
    print("Training ML models on discrete grid rho in {0.2, 0.5, 0.8} (30,000 sequences)...")
    models, scaler = train_grid_models(seed=42)

    print("\n" + "=" * 78)
    print("PART A: Unseen Off-Grid Generalization Test (1,000 trials per setting)")
    print("=" * 78)
    print(f"{'rho':>5} | {'n':>4} | {'MLE (Unbiased)':>14} | {'Linear Reg':>10} | {'Dec. Tree':>10} | {'Rand. Forest':>12} | {'Neural Net':>10}")
    print("-" * 78)
    rng2 = np.random.default_rng(123)
    for rho_u in [0.35, 0.65]:
        for n in [10, 200]:
            seqs = rng2.poisson(lam=rho_u, size=(1000, n))
            Xu = np.array([extract_features_from_sequence(s) for s in seqs])
            Xu_s = scaler.transform(Xu)
            yt = np.full(1000, rho_u)
            mle_mse = mean_squared_error(yt, Xu[:, 0])
            preds = {k: mean_squared_error(yt, m.predict(Xu_s if k in ['Linear Regression', 'Neural Network'] else Xu))
                     for k, m in models.items()}
            print(
                f"{rho_u:>5.2f} | {n:>4d} | {mle_mse:>14.5f} | {preds['Linear Regression']:>10.5f} | "
                f"{preds['Decision Tree']:>10.5f} | {preds['Random Forest']:>12.5f} | {preds['Neural Network']:>10.5f}"
            )

    print("\n" + "=" * 78)
    print("PART B: Additive Poisson Sensor Noise (rho = 0.5, n = 100, 1,500 trials)")
    print("=" * 78)
    print(f"{'Noise lam':>9} | {'Raw MLE':>10} | {'Bayes Gamma':>11} | {'Rand. Forest':>12} | {'Neural Net':>10} | {'Corrected MLE':>13}")
    print("-" * 78)
    rng3 = np.random.default_rng(42)
    n = 100
    rho = 0.5
    yt = np.full(1500, rho)
    for nl in [0.1, 0.3, 0.5]:
        seqs = rng3.poisson(lam=rho, size=(1500, n)) + rng3.poisson(lam=nl, size=(1500, n))
        Xn = np.array([extract_features_from_sequence(s) for s in seqs])
        Xn_s = scaler.transform(Xn)
        raw_mle = seqs.mean(axis=-1)
        bayes_g = (1.0 + raw_mle * n) / (1.0 + n)
        corr_mle = np.maximum(0.0, raw_mle - nl)
        rf_mse = mean_squared_error(yt, models['Random Forest'].predict(Xn))
        nn_mse = mean_squared_error(yt, models['Neural Network'].predict(Xn_s))
        print(
            f"{nl:>9.1f} | {mean_squared_error(yt, raw_mle):>10.5f} | {mean_squared_error(yt, bayes_g):>11.5f} | "
            f"{rf_mse:>12.5f} | {nn_mse:>10.5f} | {mean_squared_error(yt, corr_mle):>13.5f}"
        )


if __name__ == "__main__":
    main()
