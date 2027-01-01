import numpy as np

def rough_weights(H, lag, days=500):
    """Weight for today, yesterday, ... etc. The weights add up to 1."""
    s = np.arange(days) + 0.5   # since starts at s = 0, take midpoint for approximation
    w = 1 / ( (s + lag) * s**(H + 0.5) )
    return w / w.sum()

def rough_forecast(x, t, lag, H):
    w = rough_weights(H, lag)
    past = x[t - np.arange(len(w))]     # get volality for t days in the past including today (0 indexed)
    return np.sum(w * past)

def averages(x, t):
    """Today, the 5-day average, and the 22-day average, plus a constant."""
    return [1, x[t], x[t-4:t+1].mean(), x[t-21:t+1].mean()]

def fit_har(x, lag, split):
    days = np.arange(21, split - lag)
    A = np.array([averages(x, t) for t in days])
    b, *_ = np.linalg.lstsq(A, x[days + lag], rcond=None)
    return b