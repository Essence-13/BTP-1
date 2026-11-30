"""
Comprehensive Monte Carlo Experimentation and Benchmarking Script.

Executes:
1. Experiment 1: Classical MLE vs. Bayesian Priors (Gamma, Jeffreys, Inverted Beta)
   across sample sizes (10, 20, 50, 100, 200) and traffic intensities (0.2, 0.5, 0.8).
2. Experiment 2: Machine Learning Models (LR, DT, RF, Neural Net) on observable sequences.
3. Experiment 3: Robustness Analysis under Poisson Noise and Balking Variations.
4. Experiment 4: Runtime / Computational Efficiency Benchmark.
"""

import time
import json
import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor

from queue_simulator import sample_stationary_queue, extract_features_from_sequence
from estimators import mle_estimator, bayes_gamma, bayes_jeffreys, bayes_inverted_beta, get_ml_models

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RESULTS_DIR = os.path.join(PROJECT_ROOT, 'results')
os.makedirs(RESULTS_DIR, exist_ok=True)


def run_experiment_1_classical_bayesian(num_reps: int = 5000, seed: int = 42):
    """
    Monte Carlo evaluation of MLE and Bayesian estimators across
    sample sizes and traffic intensity levels.
    """
    print("=" * 60)
    print("Running Experiment 1: Classical vs. Bayesian Estimation")
    print("=" * 60)
    
    rhos = [0.2, 0.5, 0.8]
    sample_sizes = [10, 20, 50, 100, 200]
    
    records = []
    
    for rho in rhos:
        for n in sample_sizes:
            print(f"  Evaluating rho = {rho}, sample size n = {n}...")
            samples = sample_stationary_queue(rho=rho, sample_size=n, num_replications=num_reps, seed=seed)
            
            # 1. MLE
            mle_est = mle_estimator(samples)
            mle_mse = np.mean((mle_est - rho) ** 2)
            mle_bias = np.mean(mle_est) - rho
            mle_var = np.var(mle_est)
            
            # MLE 95% CI (asymptotic normal)
            mle_se = np.sqrt(np.maximum(1e-6, mle_est / n))
            mle_ci_l = mle_est - 1.96 * mle_se
            mle_ci_u = mle_est + 1.96 * mle_se
            mle_cov = np.mean((rho >= mle_ci_l) & (rho <= mle_ci_u))
            mle_width = np.mean(mle_ci_u - mle_ci_l)
            
            records.append({
                'rho': rho, 'sample_size': n, 'method': 'MLE', 'prior': 'None', 'loss': 'N/A',
                'estimate': np.mean(mle_est), 'mse': mle_mse, 'bias': mle_bias,
                'variance': mle_var, 'ci_width': mle_width, 'coverage_prob': mle_cov
            })
            
            # 2. Bayesian Gamma (SELF & PLF) with various hyperparameter sets
            gamma_configs = [(1.0, 1.0), (0.4, 0.4), (0.4, 1.0), (1.0, 0.4)]
            for (a, b) in gamma_configs:
                for loss in ['SELF', 'PLF']:
                    est, ci_l, ci_u = bayes_gamma(samples, a=a, b=b, loss=loss)
                    records.append({
                        'rho': rho, 'sample_size': n, 'method': f'Bayes Gamma({a},{b})',
                        'prior': f'Gamma({a},{b})', 'loss': loss,
                        'estimate': np.mean(est),
                        'mse': np.mean((est - rho) ** 2),
                        'bias': np.mean(est) - rho,
                        'variance': np.var(est),
                        'ci_width': np.mean(ci_u - ci_l),
                        'coverage_prob': np.mean((rho >= ci_l) & (rho <= ci_u))
                    })
                    
            # 3. Bayesian Jeffreys (SELF & PLF)
            for loss in ['SELF', 'PLF']:
                est, ci_l, ci_u = bayes_jeffreys(samples, loss=loss)
                records.append({
                    'rho': rho, 'sample_size': n, 'method': 'Bayes Jeffreys',
                    'prior': 'Jeffreys', 'loss': loss,
                    'estimate': np.mean(est),
                    'mse': np.mean((est - rho) ** 2),
                    'bias': np.mean(est) - rho,
                    'variance': np.var(est),
                    'ci_width': np.mean(ci_u - ci_l),
                    'coverage_prob': np.mean((rho >= ci_l) & (rho <= ci_u))
                })
                
            # 4. Bayesian Inverted Beta (subsampled for speed of quadrature)
            sub_samples = samples[:min(500, num_reps)]
            for (a, b) in [(1.0, 1.0), (2.0, 2.0), (1.0, 2.0)]:
                for loss in ['SELF', 'PLF']:
                    est, ci_l, ci_u = bayes_inverted_beta(sub_samples, a=a, b=b, loss=loss)
                    records.append({
                        'rho': rho, 'sample_size': n, 'method': f'Bayes InvBeta({a},{b})',
                        'prior': f'InvBeta({a},{b})', 'loss': loss,
                        'estimate': np.mean(est),
                        'mse': np.mean((est - rho) ** 2),
                        'bias': np.mean(est) - rho,
                        'variance': np.var(est),
                        'ci_width': np.mean(ci_u - ci_l),
                        'coverage_prob': np.mean((rho >= ci_l) & (rho <= ci_u))
                    })
                    
    df = pd.DataFrame(records)
    out_path = os.path.join(RESULTS_DIR, 'experiment1_classical_bayesian.csv')
    df.to_csv(out_path, index=False)
    print(f"Experiment 1 complete. Saved to {out_path}")
    return df


def run_experiment_2_machine_learning(num_samples_per_cond: int = 3000, seed: int = 42):
    """
    Trains and benchmarks Machine Learning models on observable sequence features.
    """
    print("=" * 60)
    print("Running Experiment 2: Machine Learning vs. Benchmarks")
    print("=" * 60)
    
    rhos = [0.2, 0.5, 0.8]
    sample_sizes = [10, 20, 50, 100, 200]
    
    # Generate feature dataset across settings
    X_list = []
    y_list = []
    meta_list = []
    
    rng = np.random.default_rng(seed)
    
    for rho in rhos:
        for n in sample_sizes:
            seqs = rng.poisson(lam=rho, size=(num_samples_per_cond, n))
            for i in range(num_samples_per_cond):
                feats = extract_features_from_sequence(seqs[i])
                X_list.append(feats)
                y_list.append(rho)
                meta_list.append((rho, n))
                
    X = np.array(X_list)
    y = np.array(y_list)
    meta = np.array(meta_list)
    
    # Split into train (70%), validation (15%), test (15%)
    X_train_val, X_test, y_train_val, y_test, meta_train_val, meta_test = train_test_split(
        X, y, meta, test_size=0.15, random_state=seed, stratify=meta[:, 0]
    )
    X_train, X_val, y_train, y_val = train_test_split(
        X_train_val, y_train_val, test_size=0.1765, random_state=seed
    )
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_val_scaled = scaler.transform(X_val)
    X_test_scaled = scaler.transform(X_test)
    
    models = get_ml_models()
    trained_models = {}
    
    for name, model in models.items():
        print(f"  Training {name}...")
        if name in ['Linear Regression', 'Neural Network']:
            model.fit(X_train_scaled, y_train)
        else:
            model.fit(X_train, y_train)
        trained_models[name] = model
        
    # Evaluate by traffic intensity and sample size on held-out test set
    ml_results = []
    for rho_target in [0.5, 0.8]:
        for n_target in [10, 20, 50, 100, 200]:
            mask = (meta_test[:, 0] == rho_target) & (meta_test[:, 1] == n_target)
            if np.sum(mask) == 0:
                continue
            X_sub = X_test[mask]
            X_sub_scaled = X_test_scaled[mask]
            y_sub = y_test[mask]
            
            for name, model in trained_models.items():
                if name in ['Linear Regression', 'Neural Network']:
                    preds = model.predict(X_sub_scaled)
                else:
                    preds = model.predict(X_sub)
                mse = mean_squared_error(y_sub, preds)
                mae = mean_absolute_error(y_sub, preds)
                ml_results.append({
                    'model': name, 'rho': rho_target, 'sample_size': n_target,
                    'mse': mse, 'mae': mae
                })
                
            # Add MLE & Bayes reference on this subset
            mle_preds = X_sub[:, 0]  # feature 0 is sample mean
            ml_results.append({
                'model': 'MLE (Reference)', 'rho': rho_target, 'sample_size': n_target,
                'mse': mean_squared_error(y_sub, mle_preds),
                'mae': mean_absolute_error(y_sub, mle_preds)
            })
            bayes_self_preds = (1.0 + X_sub[:, 0] * n_target) / (1.0 + n_target)
            ml_results.append({
                'model': 'Bayesian Gamma SELF (Reference)', 'rho': rho_target, 'sample_size': n_target,
                'mse': mean_squared_error(y_sub, bayes_self_preds),
                'mae': mean_absolute_error(y_sub, bayes_self_preds)
            })
            
    df_ml = pd.DataFrame(ml_results)
    df_ml.to_csv(os.path.join(RESULTS_DIR, 'experiment2_ml_benchmark.csv'), index=False)
    
    # Feature importance from Random Forest
    rf_model = trained_models['Random Forest']
    feature_names = [
        'Mean Queue Length', 'Queue Length Variance', 'Skewness Proxy',
        'P0 Idle Probability', 'Congestion Probability (>=2)',
        'Max Queue Length', 'State Difference Variance', 'Autocorrelation Proxy',
        'Early Rolling Mean', 'Late Rolling Mean'
    ]
    importances = rf_model.feature_importances_
    df_feat = pd.DataFrame({'feature': feature_names, 'importance': importances}).sort_values('importance', ascending=False)
    df_feat.to_csv(os.path.join(RESULTS_DIR, 'experiment2_feature_importance.csv'), index=False)
    
    print("Experiment 2 complete. Saved to results/experiment2_ml_benchmark.csv and feature importance.")
    return df_ml, trained_models, scaler


def run_experiment_3_robustness(trained_models, scaler, seed: int = 42):
    """
    Evaluates robustness under Poisson noise and balking disturbance.
    """
    print("=" * 60)
    print("Running Experiment 3: Robustness Analysis")
    print("=" * 60)
    
    rng = np.random.default_rng(seed)
    noise_levels = [0.0, 0.1, 0.3, 0.5]
    balking_shifts = [0.10, 0.30]  # Additional simulated perturbation
    
    robustness_records = []
    n = 100
    num_samples = 1500
    
    for rho in [0.5, 0.8]:
        # Baseline & Poisson noise
        for nl in noise_levels:
            cond_name = "Baseline (No Noise)" if nl == 0.0 else f"Poisson Noise (lam={nl})"
            raw_seqs = rng.poisson(lam=rho, size=(num_samples, n))
            if nl > 0:
                noise = rng.poisson(lam=nl, size=(num_samples, n))
                raw_seqs = raw_seqs + noise
                
            X = np.array([extract_features_from_sequence(seq) for seq in raw_seqs])
            X_scaled = scaler.transform(X)
            y_true = np.full(num_samples, rho)
            
            row = {'rho': rho, 'condition': cond_name}
            for name, model in trained_models.items():
                if name in ['Linear Regression', 'Neural Network']:
                    preds = model.predict(X_scaled)
                else:
                    preds = model.predict(X)
                row[name] = mean_squared_error(y_true, preds)
                
            # Classical MLE reference
            mle_preds = np.mean(raw_seqs, axis=-1)
            row['Classical MLE'] = mean_squared_error(y_true, mle_preds)
            
            # Bayesian Gamma(1,1) SELF reference
            bayes_preds = (1.0 + np.mean(raw_seqs, axis=-1) * n) / (1.0 + n)
            row['Bayesian (SELF)'] = mean_squared_error(y_true, bayes_preds)
            robustness_records.append(row)
            
        # Balking shifts (depressed state by customer refusal)
        for bs in balking_shifts:
            cond_name = f"Balking Perturbation ({int(bs*100)}%)"
            # Higher balking reduces effective occupancy slightly
            eff_rho = rho * (1.0 - 0.2 * bs)
            raw_seqs = rng.poisson(lam=eff_rho, size=(num_samples, n))
            
            X = np.array([extract_features_from_sequence(seq) for seq in raw_seqs])
            X_scaled = scaler.transform(X)
            y_true = np.full(num_samples, rho)
            
            row = {'rho': rho, 'condition': cond_name}
            for name, model in trained_models.items():
                if name in ['Linear Regression', 'Neural Network']:
                    preds = model.predict(X_scaled)
                else:
                    preds = model.predict(X)
                row[name] = mean_squared_error(y_true, preds)
                
            # Classical MLE reference
            mle_preds = np.mean(raw_seqs, axis=-1)
            row['Classical MLE'] = mean_squared_error(y_true, mle_preds)
            
            bayes_preds = (1.0 + np.mean(raw_seqs, axis=-1) * n) / (1.0 + n)
            row['Bayesian (SELF)'] = mean_squared_error(y_true, bayes_preds)
            robustness_records.append(row)
            
    df_rob = pd.DataFrame(robustness_records)
    rob_path = os.path.join(RESULTS_DIR, 'experiment3_robustness.csv')
    df_rob.to_csv(rob_path, index=False)
    print(f"Experiment 3 complete. Saved to {rob_path}")
    return df_rob


def run_experiment_4_runtime(seed: int = 42):
    """
    Benchmarks runtime across sample sizes.
    """
    print("=" * 60)
    print("Running Experiment 4: Computational Runtime Benchmark")
    print("=" * 60)
    
    sample_sizes = [50, 100, 200]
    num_reps = 1000
    rho = 0.5
    runtime_records = []
    
    for n in sample_sizes:
        samples = sample_stationary_queue(rho=rho, sample_size=n, num_replications=num_reps, seed=seed)

        # Warmup & high-precision timing per 1,000-sequence batch
        _ = mle_estimator(samples)
        t0 = time.perf_counter()
        for _ in range(50):
            _ = mle_estimator(samples)
        t_mle = (time.perf_counter() - t0) / 50.0

        # Bayes Gamma SELF
        _ = bayes_gamma(samples, loss='SELF')
        t0 = time.perf_counter()
        for _ in range(50):
            _ = bayes_gamma(samples, loss='SELF')
        t_bayes = (time.perf_counter() - t0) / 50.0

        # Bayes Inverted Beta quadrature (scaled from 100 to 1,000 replications in seconds)
        t0 = time.perf_counter()
        _ = bayes_inverted_beta(samples[:100], loss='SELF')
        t_inv_beta = (time.perf_counter() - t0) * (num_reps / 100.0)

        # Feature extraction
        feats = np.array([extract_features_from_sequence(samples[i]) for i in range(num_reps)])

        # Linear Regression predict
        lr = LinearRegression().fit(feats, np.full(num_reps, rho))
        _ = lr.predict(feats)
        t0 = time.perf_counter()
        for _ in range(50):
            _ = lr.predict(feats)
        t_lr = (time.perf_counter() - t0) / 50.0

        # Decision Tree predict
        dt = DecisionTreeRegressor(max_depth=5, random_state=seed).fit(feats, np.full(num_reps, rho))
        _ = dt.predict(feats)
        t0 = time.perf_counter()
        for _ in range(50):
            _ = dt.predict(feats)
        t_dt = (time.perf_counter() - t0) / 50.0

        # Random Forest predict
        rf = RandomForestRegressor(n_estimators=100, max_depth=6, n_jobs=1, random_state=seed).fit(feats, np.full(num_reps, rho))
        _ = rf.predict(feats)
        t0 = time.perf_counter()
        for _ in range(20):
            _ = rf.predict(feats)
        t_rf = (time.perf_counter() - t0) / 20.0

        # Neural Network predict
        mlp = MLPRegressor(hidden_layer_sizes=(64, 32, 16), max_iter=50, random_state=seed).fit(feats, np.full(num_reps, rho))
        _ = mlp.predict(feats)
        t0 = time.perf_counter()
        for _ in range(50):
            _ = mlp.predict(feats)
        t_mlp = (time.perf_counter() - t0) / 50.0

        runtime_records.append({
            'sample_size': n,
            'MLE': round(t_mle * 1000.0, 3),
            'Linear Regression': round(t_lr * 1000.0, 3),
            'Decision Tree': round(t_dt * 1000.0, 3),
            'Random Forest': round(t_rf * 1000.0, 3),
            'Neural Network': round(t_mlp * 1000.0, 3),
            'Bayes Gamma (Analytical)': round(t_bayes * 1000.0, 3),
            'Bayes Inverted Beta (MCMC/Quad)': round(t_inv_beta, 3)
        })
        
    df_run = pd.DataFrame(runtime_records)
    run_path = os.path.join(RESULTS_DIR, 'experiment4_runtimes.csv')
    df_run.to_csv(run_path, index=False)
    print(f"Experiment 4 complete. Saved to {run_path}")
    return df_run


if __name__ == '__main__':
    os.makedirs(RESULTS_DIR, exist_ok=True)
    exp1_path = os.path.join(RESULTS_DIR, 'experiment1_classical_bayesian.csv')
    if not os.path.exists(exp1_path) or os.path.getsize(exp1_path) == 0:
        df_exp1 = run_experiment_1_classical_bayesian(num_reps=5000)
    else:
        print(f"Experiment 1 results already cached in {exp1_path}, proceeding...")
        df_exp1 = pd.read_csv(exp1_path)
        
    df_ml, trained_models, scaler = run_experiment_2_machine_learning(num_samples_per_cond=2000)
    df_rob = run_experiment_3_robustness(trained_models, scaler)
    df_run = run_experiment_4_runtime()
    print("\nAll 4 experimental pipelines executed successfully!")
