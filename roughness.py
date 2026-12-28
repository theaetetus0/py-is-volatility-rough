import numpy as np

LAGS = np.arange(1,31)

def m(x, lag):
    moves = x[lag:] - x[:-lag]
    return np.mean(moves**2)

def hurst(x):
    sizes = []
    for lag in LAGS:
        sizes.append(m(x, lag))
    
    slope, intercept = np.polyfit(np.log(LAGS), np.log(sizes), 1)
    return slope / 2