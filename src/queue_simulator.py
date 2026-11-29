"""
Queue Simulator for M/M/1 Queue with Balking.

System Dynamics:
- Arrival process: Poisson with rate lambda
- Balking rule: A customer arriving when there are n customers in the system joins
  with probability beta_n = 1 / (n + 1) and balks with probability n / (n + 1).
- Effective arrival rate at state n: lambda_n = lambda / (n + 1)
- Service process: Exponential with service rate mu
- Traffic intensity: rho = lambda / mu

Steady-state distribution:
  P_n = P_0 * (rho^n / n!)
  Since sum(P_n) = 1, P_0 = exp(-rho), hence P_n = (exp(-rho) * rho^n) / n!
  This is analytically identical to a Poisson distribution with parameter rho.
"""

import numpy as np
import pandas as pd


class MM1BalkingDiscreteEventSimulator:
    """Continuous-time discrete-event simulation of an M/M/1 queue with balking."""
    
    def __init__(self, lam: float, mu: float, seed: int = None):
        self.lam = float(lam)
        self.mu = float(mu)
        self.rho = self.lam / self.mu
        self.rng = np.random.default_rng(seed)
        
    def run_simulation(self, max_events: int = 50000, warmup_events: int = 5000):
        """
        Simulate using next-event time progression.
        Returns a time-series record of transitions and system states.
        """
        current_time = 0.0
        current_state = 0
        
        times = []
        states = []
        events = []  # 'arrival_joined', 'arrival_balked', 'departure'
        
        # Next arrival time
        next_arrival = self.rng.exponential(1.0 / self.lam)
        next_departure = float('inf')
        
        event_count = 0
        total_arrivals = 0
        balked_arrivals = 0
        
        while event_count < max_events:
            if next_arrival < next_departure:
                # Arrival occurs
                current_time = next_arrival
                total_arrivals += 1
                
                # Check balking decision: joins with probability 1 / (n + 1)
                join_prob = 1.0 / (current_state + 1.0)
                if self.rng.random() < join_prob:
                    current_state += 1
                    events.append('arrival_joined')
                    # If this customer starts service
                    if current_state == 1:
                        next_departure = current_time + self.rng.exponential(1.0 / self.mu)
                else:
                    balked_arrivals += 1
                    events.append('arrival_balked')
                
                next_arrival = current_time + self.rng.exponential(1.0 / self.lam)
            else:
                # Departure occurs
                current_time = next_departure
                current_state -= 1
                events.append('departure')
                
                if current_state > 0:
                    next_departure = current_time + self.rng.exponential(1.0 / self.mu)
                else:
                    next_departure = float('inf')
            
            times.append(current_time)
            states.append(current_state)
            event_count += 1
            
        times = np.array(times)
        states = np.array(states)
        
        # Discard warmup
        valid_idx = warmup_events
        times_w = times[valid_idx:] - times[valid_idx]
        states_w = states[valid_idx:]
        events_w = events[valid_idx:]
        
        return {
            'times': times_w,
            'states': states_w,
            'events': events_w,
            'total_arrivals': total_arrivals,
            'balked_arrivals': balked_arrivals,
            'balk_fraction': balked_arrivals / max(1, total_arrivals),
            'rho': self.rho
        }


def sample_stationary_queue(rho: float, sample_size: int, num_replications: int = 10000, seed: int = None):
    """
    Generate independent replications of queue state observations from the analytical
    stationary distribution Poisson(rho) as established in the paper (Eq 4).
    
    Returns:
        samples: ndarray of shape (num_replications, sample_size)
    """
    rng = np.random.default_rng(seed)
    return rng.poisson(lam=rho, size=(num_replications, sample_size))


def extract_features_from_sequence(seq: np.ndarray) -> np.ndarray:
    """
    Extract observable features from an observed sequence of queue lengths.
    Features:
      1. Mean queue length
      2. Variance of queue lengths
      3. Skewness proxy (mean - median)
      4. Fraction of states == 0 (idle probability proxy)
      5. Fraction of states >= 2 (congestion proxy)
      6. Lag-1 autocorrelation proxy
      7. Rolling mean (first half vs second half)
      8. Max queue length observed
    """
    n = len(seq)
    mean_val = np.mean(seq)
    var_val = np.var(seq)
    median_val = np.median(seq)
    p0_proxy = np.mean(seq == 0)
    p_high_proxy = np.mean(seq >= 2)
    max_val = np.max(seq)
    
    # Lag-1 difference / correlation proxy
    if n > 1:
        diff_var = float(np.var(np.diff(seq)))
        s1 = np.std(seq[:-1])
        s2 = np.std(seq[1:])
        if s1 > 1e-5 and s2 > 1e-5:
            lag1_corr = float(np.corrcoef(seq[:-1], seq[1:])[0, 1])
            if np.isnan(lag1_corr):
                lag1_corr = 0.0
        else:
            lag1_corr = 0.0
    else:
        diff_var = 0.0
        lag1_corr = 0.0
        
    half = max(1, n // 2)
    mean_h1 = np.mean(seq[:half])
    mean_h2 = np.mean(seq[half:])
    
    return np.array([
        mean_val,
        var_val,
        mean_val - median_val,
        p0_proxy,
        p_high_proxy,
        max_val,
        diff_var,
        lag1_corr,
        mean_h1,
        mean_h2
    ])
