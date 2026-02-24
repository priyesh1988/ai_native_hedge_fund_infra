
import numpy as np

def calculate_var_es(returns, confidence=0.95):
    var = np.percentile(returns, (1 - confidence) * 100)
    es = returns[returns <= var].mean()
    return var, es
