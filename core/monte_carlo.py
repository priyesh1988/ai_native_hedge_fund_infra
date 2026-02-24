
import numpy as np

def monte_carlo_simulation(mu=0.001, sigma=0.02, days=252, paths=1000):
    simulations = []
    for _ in range(paths):
        returns = np.random.normal(mu, sigma, days)
        price_path = np.cumprod(1 + returns)
        simulations.append(price_path)
    return np.array(simulations)
