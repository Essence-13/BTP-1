"""
Estimation Framework for Traffic Intensity (rho) in M/M/1 Queue with Balking.

Covers:
1. Classical Maximum Likelihood Estimation (MLE)
2. Bayesian Estimation:
   - Gamma Prior under SELF and PLF
   - Jeffreys Prior under SELF and PLF
   - Inverted Beta Prior under SELF and PLF
   - 95% Credible Intervals & Coverage Probabilities
3. Machine Learning Models:
   - Linear Regression
   - Decision Tree Regressor
   - Random Forest Regressor
   - Multi-Layer Perceptron (Neural Network)
"""

import numpy as np
import scipy.stats as stats
import scipy.integrate as integrate
import scipy.special as sp
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor


# ==========================================
# 1. CLASSICAL ESTIMATION (MLE)
# ==========================================
def mle_estimator(samples: np.ndarray) -> np.ndarray:
    """
    Computes Maximum Likelihood Estimator:
    rho_hat = (1/n) * sum(x_i) = y / n
    where samples has shape (num_replications, n) or (n,).
    """
    return np.mean(samples, axis=-1)


# ==========================================
# 2. BAYESIAN ESTIMATION
# ==========================================
def bayes_gamma(samples: np.ndarray, a: float = 1.0, b: float = 1.0, loss: str = 'SELF'):
    """
    Bayesian Estimator under Gamma Prior: tau(rho) ~ Gamma(a, b).
    Posterior is Gamma(shape = a + y, rate = b + n).
    """
    n = samples.shape[-1]
    y = np.sum(samples, axis=-1)
    
    if loss.upper() == 'SELF':
        est = (a + y) / (b + n)
    elif loss.upper() == 'PLF':
        est = np.sqrt((a + y) * (a + y + 1.0)) / (b + n)
    else:
        raise ValueError(f"Unknown loss: {loss}")
        
    # 95% Credible interval calculation
    ci_lower = stats.gamma.ppf(0.025, a=a + y, scale=1.0 / (b + n))
    ci_upper = stats.gamma.ppf(0.975, a=a + y, scale=1.0 / (b + n))
    
    return est, ci_lower, ci_upper


def bayes_jeffreys(samples: np.ndarray, loss: str = 'SELF'):
    """
    Bayesian Estimator under Jeffreys Prior: tau(rho) ~ 1 / sqrt(rho).
    Equivalent to Gamma(a=0.5, b=0).
    Posterior is Gamma(shape = y + 0.5, rate = n).
    """
    n = samples.shape[-1]
    y = np.sum(samples, axis=-1)
    
    if loss.upper() == 'SELF':
        est = (y + 0.5) / n
    elif loss.upper() == 'PLF':
        est = np.sqrt((y + 0.5) * (y + 1.5)) / n
    else:
        raise ValueError(f"Unknown loss: {loss}")
        
    ci_lower = stats.gamma.ppf(0.025, a=y + 0.5, scale=1.0 / n)
    ci_upper = stats.gamma.ppf(0.975, a=y + 0.5, scale=1.0 / n)
    
    return est, ci_lower, ci_upper


def bayes_inverted_beta(samples: np.ndarray, a: float = 2.0, b: float = 2.0, loss: str = 'SELF'):
    """
    Bayesian Estimator under Inverted Beta Prior:
    tau(rho) = (1 / B(a, b)) * rho^(a-1) / (1 + rho)^(a+b).
    Posterior: g(rho|x) proportional to (1 + rho)^(-(a+b)) * rho^(a+y-1) * exp(-n*rho).
    
    Uses robust numerical quadrature with peak centering for exact integration.
    """
    n = samples.shape[-1]
    y_vals = np.sum(samples, axis=-1)
    
    # Vectorized computation for arrays of replications
    if np.ndim(y_vals) == 0:
        y_vals = np.array([y_vals])
        scalar = True
    else:
        scalar = False
        
    estimates = np.zeros(len(y_vals))
    ci_lowers = np.zeros(len(y_vals))
    ci_uppers = np.zeros(len(y_vals))
    
    for i, y in enumerate(y_vals):
        # Peak of integrand is approximately around rho0 = (a+y-1) / n
        rho0 = max(0.01, (a + y - 1.0) / (n + 0.1))
        
        # Log posterior kernel to avoid numerical overflow
        def log_kernel(rho):
            if rho <= 0:
                return -1e10
            return (a + y - 1.0) * np.log(rho) - (a + b) * np.log1p(rho) - n * rho
            
        log_k0 = log_kernel(rho0)
        
        def kernel(rho):
            return np.exp(log_kernel(rho) - log_k0)
            
        def num_self(rho):
            return rho * kernel(rho)
            
        def num_plf(rho):
            return (rho ** 2) * kernel(rho)
            
        denom, _ = integrate.quad(kernel, 0, np.inf, limit=200)
        if denom <= 0 or np.isnan(denom):
            # Fallback to analytical Gamma approximation if quadrature fails
            denom = 1.0
            e_rho = (a + y) / (b + n)
            e_rho2 = ((a + y) * (a + y + 1.0)) / ((b + n) ** 2)
        else:
            int_self, _ = integrate.quad(num_self, 0, np.inf, limit=200)
            e_rho = int_self / denom
            int_plf, _ = integrate.quad(num_plf, 0, np.inf, limit=200)
            e_rho2 = int_plf / denom
            
        if loss.upper() == 'SELF':
            estimates[i] = e_rho
        else:
            estimates[i] = np.sqrt(max(0.0, e_rho2))
            
        # Credible intervals approximated via posterior standard deviation
        post_var = max(1e-6, e_rho2 - (e_rho ** 2))
        post_sd = np.sqrt(post_var)
        ci_lowers[i] = max(0.0, e_rho - 1.96 * post_sd)
        ci_uppers[i] = e_rho + 1.96 * post_sd
        
    if scalar:
        return estimates[0], ci_lowers[0], ci_uppers[0]
    return estimates, ci_lowers, ci_uppers


# ==========================================
# 3. MACHINE LEARNING MODELS
# ==========================================
def get_ml_models():
    """Returns initialized dictionary of machine learning estimators."""
    return {
        'Linear Regression': LinearRegression(),
        'Decision Tree': DecisionTreeRegressor(max_depth=5, random_state=42),
        'Random Forest': RandomForestRegressor(n_estimators=100, max_depth=6, random_state=42, n_jobs=-1),
        'Neural Network': MLPRegressor(hidden_layer_sizes=(64, 32, 16), activation='relu',
                                     alpha=0.01, learning_rate_init=0.005, max_iter=200, random_state=42)
    }
