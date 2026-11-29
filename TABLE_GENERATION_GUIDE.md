# Table Provenance & Script Generation Guide

This document maps every table in the final B.Tech. Project report ([`report/final_report.tex`](report/final_report.tex) / [`report/final_report.pdf`](report/final_report.pdf))—both **Main Report Tables** and **Appendix Tables A.1–A.16** (reproducing Paper Tables 1–16 of Ammar, Das, & Al Harbi, *Applied Soft Computing*, 2025)—to the exact Python scripts, functions, CSV datasets, and figure generators that produced them.

---

## 1. Script Architecture Overview

| Script | Responsibility | Output Files Produced |
| :--- | :--- | :--- |
| [`src/queue_simulator.py`](src/queue_simulator.py) | Stationary queue sampling (`sample_stationary_queue`) & 10-feature telemetry extraction (`extract_features_from_sequence`) | Called in memory by `experiments.py` and `appendix_simulation.py` |
| [`src/estimators.py`](src/estimators.py) | Closed-form & numerical estimators (`mle_estimator`, `bayes_gamma`, `bayes_jeffreys`, `bayes_inverted_beta`, `get_ml_models`) | Called in memory by `experiments.py` and `appendix_simulation.py` |
| [`src/experiments.py`](src/experiments.py) | Core Monte Carlo, ML, robustness, and runtime benchmark pipelines (`run_experiment_1` through `run_experiment_4`) | `results/experiment1_classical_bayesian.csv`, `experiment2_ml_benchmark.csv`, `experiment2_feature_importance.csv`, `experiment3_robustness.csv`, `experiment4_runtimes.csv` |
| [`src/appendix_simulation.py`](src/appendix_simulation.py) | Supplementary Bayesian Inverted Beta hyperparameter sweeps (`run_appendix_extra_priors`) required for Paper Tables 2, 3, 4, and 7 | `results/appendix_extra_priors.csv` |
| [`src/generate_visualizations.py`](src/generate_visualizations.py) | Publication-ready charts (`plot_fig1` through `plot_fig13`) | `figures/fig1_*.png` through `figures/fig13_*.png` |

---

## 2. Main Report Tables

| Report Table | Topic | Generating Script & Function | Source CSV File | Linked Visual(s) |
| :--- | :--- | :--- | :--- | :--- |
| **Table 1** (`tab:bayes_priors_summary`) | Bayesian Priors & Loss Functions ($n=10, \rho=0.5$) | [`src/experiments.py`](src/experiments.py) → `run_experiment_1_classical_bayesian()` | [`results/experiment1_classical_bayesian.csv`](results/experiment1_classical_bayesian.csv) | `plot_fig10_priors_loss_comparison()` → `figures/fig10_priors_loss_comparison.png` |
| **Table 2** (`tab:mse_bias_coverage`) | Monte Carlo MSE, Bias, 95% CI Width & Coverage ($N=5,000$) | [`src/experiments.py`](src/experiments.py) → `run_experiment_1_classical_bayesian()` | [`results/experiment1_classical_bayesian.csv`](results/experiment1_classical_bayesian.csv) | `plot_fig11_ci_coverage_and_bias()` → `figures/fig11_ci_coverage_and_bias.png` |
| **Table 3** (`tab:paper_vs_sim_mle`) | Replication Comparison: Classical MLE (Paper Table 1 vs. Sim) | [`src/experiments.py`](src/experiments.py) → `run_experiment_1_classical_bayesian()` (`method == 'MLE'`) | [`results/experiment1_classical_bayesian.csv`](results/experiment1_classical_bayesian.csv) | `plot_fig9_paper_vs_simulation()` → `figures/fig9_paper_vs_simulation.png` |
| **Table 4** (`tab:paper_vs_sim_ml`) | ML Benchmark at $\rho = 0.5$ (Paper Table 11 vs. Sim) | [`src/experiments.py`](src/experiments.py) → `run_experiment_2_machine_learning()` | [`results/experiment2_ml_benchmark.csv`](results/experiment2_ml_benchmark.csv) | `plot_fig3_ml_model_comparison()`, `plot_fig9_paper_vs_simulation()` |
| **Table 5** (Paradigm Matrix) | Qualitative Comparison of Estimation Paradigms | Synthesized from `run_experiment_1`–`run_experiment_4` + Section 4 derivations | All `results/*.csv` | `figures/fig7_robustness_analysis.png`, `figures/fig8_computational_efficiency.png` |

---

## 3. Appendix Tables A.1–A.16 (Contrasting Paper Tables 1–16)

| Appendix Table | Paper Reference | Simulated Data Script & Function | Source CSV File(s) & Exact Filter | Linked Appendix Visual |
| :--- | :--- | :--- | :--- | :--- |
| **Table A.1** | **Paper Table 1** (Classical MLE across $\rho \in \{0.2, 0.5, 0.8\}$, $n \in \{10..200\}$) | [`src/experiments.py`](src/experiments.py) → `run_experiment_1_classical_bayesian()` (uses `mle_estimator`) | [`results/experiment1_classical_bayesian.csv`](results/experiment1_classical_bayesian.csv) (`method == 'MLE'`) | [`figures/fig1_mle_convergence.png`](figures/fig1_mle_convergence.png), [`figures/fig9_paper_vs_simulation.png`](figures/fig9_paper_vs_simulation.png) |
| **Table A.2** | **Paper Table 2** (Priors at $\rho = 0.2$, `Beta/InvBeta(0.5,0.5)..(5,5)` + MLE) | [`src/experiments.py`](src/experiments.py) (`(1,1),(2,2),MLE`) + [`src/appendix_simulation.py`](src/appendix_simulation.py) (`(0.5,0.5),(3,3),(5,5)`) | `experiment1_classical_bayesian.csv` + [`results/appendix_extra_priors.csv`](results/appendix_extra_priors.csv) (`rho == 0.2, sample_size == 10, loss == 'SELF'`) | [`figures/fig12_appendix_bayesian_comparison.png`](figures/fig12_appendix_bayesian_comparison.png) (Panel a) |
| **Table A.3** | **Paper Table 3** (Priors at $\rho = 0.5$, `Beta/InvBeta(0.5,0.5)..(5,5)` + MLE) | [`src/experiments.py`](src/experiments.py) (`(1,1),(2,2),MLE`) + [`src/appendix_simulation.py`](src/appendix_simulation.py) (`(0.5,0.5),(3,3),(5,5)`) | `experiment1_classical_bayesian.csv` + [`results/appendix_extra_priors.csv`](results/appendix_extra_priors.csv) (`rho == 0.5, sample_size == 10, loss == 'SELF'`) | [`figures/fig12_appendix_bayesian_comparison.png`](figures/fig12_appendix_bayesian_comparison.png) (Panel a) |
| **Table A.4** | **Paper Table 4** (Inverted Beta priors at $\rho = 0.2$ under SELF) | [`src/experiments.py`](src/experiments.py) (`(1,1),(1,2),(2,2)`) + [`src/appendix_simulation.py`](src/appendix_simulation.py) (`(2,1)`) | `experiment1_classical_bayesian.csv` + `appendix_extra_priors.csv` (`rho == 0.2, prior.startswith('InvBeta'), loss == 'SELF'`) | [`figures/fig12_appendix_bayesian_comparison.png`](figures/fig12_appendix_bayesian_comparison.png) (Panel b) |
| **Table A.5** | **Paper Table 5** (Gamma priors at $\rho = 0.2$ under SELF) | [`src/experiments.py`](src/experiments.py) → `run_experiment_1_classical_bayesian()` (uses `bayes_gamma`) | [`results/experiment1_classical_bayesian.csv`](results/experiment1_classical_bayesian.csv) (`rho == 0.2, prior.startswith('Gamma'), loss == 'SELF'`) | [`figures/fig12_appendix_bayesian_comparison.png`](figures/fig12_appendix_bayesian_comparison.png) (Panel b) |
| **Table A.6** | **Paper Table 6** (Jeffreys prior at $\rho = 0.2$ under SELF) | [`src/experiments.py`](src/experiments.py) → `run_experiment_1_classical_bayesian()` (uses `bayes_jeffreys`) | [`results/experiment1_classical_bayesian.csv`](results/experiment1_classical_bayesian.csv) (`rho == 0.2, prior == 'Jeffreys', loss == 'SELF'`) | [`figures/fig12_appendix_bayesian_comparison.png`](figures/fig12_appendix_bayesian_comparison.png) (Panel b) |
| **Table A.7** | **Paper Table 7** (Inverted Beta priors at $\rho = 0.2$ under PLF) | [`src/experiments.py`](src/experiments.py) (`(1,1),(1,2),(2,2)`) + [`src/appendix_simulation.py`](src/appendix_simulation.py) (`(2,1)`) | `experiment1_classical_bayesian.csv` + `appendix_extra_priors.csv` (`rho == 0.2, prior.startswith('InvBeta'), loss == 'PLF'`) | [`figures/fig10_priors_loss_comparison.png`](figures/fig10_priors_loss_comparison.png) |
| **Table A.8** | **Paper Table 8** (Gamma priors at $\rho = 0.2$ under PLF) | [`src/experiments.py`](src/experiments.py) → `run_experiment_1_classical_bayesian()` (uses `bayes_gamma(..., loss='PLF')`) | [`results/experiment1_classical_bayesian.csv`](results/experiment1_classical_bayesian.csv) (`rho == 0.2, prior.startswith('Gamma'), loss == 'PLF'`) | [`figures/fig2_bayesian_loss_functions.png`](figures/fig2_bayesian_loss_functions.png) |
| **Table A.9** | **Paper Table 9** (Jeffreys prior at $\rho = 0.2$ under PLF) | [`src/experiments.py`](src/experiments.py) → `run_experiment_1_classical_bayesian()` (uses `bayes_jeffreys(..., loss='PLF')`) | [`results/experiment1_classical_bayesian.csv`](results/experiment1_classical_bayesian.csv) (`rho == 0.2, prior == 'Jeffreys', loss == 'PLF'`) | [`figures/fig12_appendix_bayesian_comparison.png`](figures/fig12_appendix_bayesian_comparison.png) (Panel b) |
| **Table A.10** | **Paper Table 10** (Overall ML vs. MLE & Bayes at $\rho \in \{0.5, 0.8\}$) | [`src/experiments.py`](src/experiments.py) → `run_experiment_2_machine_learning()` | [`results/experiment2_ml_benchmark.csv`](results/experiment2_ml_benchmark.csv) (grouped mean across `sample_size`) | [`figures/fig13_appendix_ml_robustness_runtime.png`](figures/fig13_appendix_ml_robustness_runtime.png) (Panel a) |
| **Table A.11** | **Paper Table 11** (ML MSE across sample sizes $n \in \{10, 200\}$) | [`src/experiments.py`](src/experiments.py) → `run_experiment_2_machine_learning()` | [`results/experiment2_ml_benchmark.csv`](results/experiment2_ml_benchmark.csv) (`sample_size.isin([10, 200])`) | [`figures/fig3_ml_model_comparison.png`](figures/fig3_ml_model_comparison.png) |
| **Table A.12** | **Paper Table 12** (Random Forest feature importance scores) | [`src/experiments.py`](src/experiments.py) → `run_experiment_2_machine_learning()` (`rf_model.feature_importances_`) | [`results/experiment2_feature_importance.csv`](results/experiment2_feature_importance.csv) | [`figures/fig5_feature_importance.png`](figures/fig5_feature_importance.png) |
| **Table A.13** | **Paper Table 13** (ML robustness under Poisson noise & balking shifts) | [`src/experiments.py`](src/experiments.py) → `run_experiment_3_robustness()` | [`results/experiment3_robustness.csv`](results/experiment3_robustness.csv) | [`figures/fig7_robustness_analysis.png`](figures/fig7_robustness_analysis.png), [`figures/fig13_appendix_ml_robustness_runtime.png`](figures/fig13_appendix_ml_robustness_runtime.png) (Panel b) |
| **Table A.14** | **Paper Table 14** (ML vs. Bayesian predictive accuracy on observable data) | [`src/experiments.py`](src/experiments.py) → `run_experiment_2_machine_learning()` | [`results/experiment2_ml_benchmark.csv`](results/experiment2_ml_benchmark.csv) (`sample_size == 10`) | [`figures/fig9_paper_vs_simulation.png`](figures/fig9_paper_vs_simulation.png) (Panel b) |
| **Table A.15** | **Paper Table 15** (Robustness comparison: ML range vs. Bayesian MSE) | [`src/experiments.py`](src/experiments.py) → `run_experiment_3_robustness()` | [`results/experiment3_robustness.csv`](results/experiment3_robustness.csv) (`rho == 0.5`; `[min, max]` over LR/DT/RF/NN vs. `Bayesian (SELF)`) | [`figures/fig13_appendix_ml_robustness_runtime.png`](figures/fig13_appendix_ml_robustness_runtime.png) (Panel b) |
| **Table A.16** | **Paper Table 16** (Computational runtime benchmark at $n \in \{50, 100, 200\}$) | [`src/experiments.py`](src/experiments.py) → `run_experiment_4_runtime()` | [`results/experiment4_runtimes.csv`](results/experiment4_runtimes.csv) | [`figures/fig8_computational_efficiency.png`](figures/fig8_computational_efficiency.png) |

---

## 4. Full Reproduction Commands

```bash
# 1. Run core experiments (CSVs in results/)
./venv/bin/python src/experiments.py

# 2. Run supplementary Appendix prior sweeps (results/appendix_extra_priors.csv)
./venv/bin/python src/appendix_simulation.py

# 3. Generate all 13 publication figures (figures/fig1..fig13)
./venv/bin/python src/generate_visualizations.py

# 4. Compile LaTeX Report and Beamer Presentation PDFs
./bin/tectonic report/final_report.tex -o report/
./bin/tectonic presentation/presentation.tex -o presentation/
```
