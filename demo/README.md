# Live Professor Demo Scripts

Run all commands from the repository root (`BTP_FRESH`) using `./venv/bin/python`:

| Script | Purpose | Approx. Runtime | Modifies CSVs? |
| :--- | :--- | :---: | :---: |
| `demo/demo_1_des_vs_poisson.py` | Physical DES verification across `rho in {0.2, 0.5, 0.8}` (or `--rho 1.5`) | ~5 s | No (read-only) |
| `demo/demo_2_live_estimation.py` | Quick live MLE + 3 Bayesian priors on uniform-time DES snapshots (`--rho 0.5 --n 50`) | <1 s | No (read-only) |
| `demo/demo_3_offgrid_and_noise.py` | Unseen off-grid `rho in {0.35, 0.65}` test & noise-corrected MLE audit | ~12 s | No (read-only) |
| `demo/demo_4_force_exp1.py` | Forces fresh Experiment 1 run (`run_experiment_1_classical_bayesian`) bypassing cache | ~35 s | Yes (`experiment1_classical_bayesian.csv`) |
