import numpy as np
from data import load, log_vol
from forecast import rough_forecast, averages, fit_har
from roughness import hurst

x = log_vol(load()).to_numpy()
split = 2500    # split for train before, we test after
H = hurst(x[:split])    # training days only

for lag in (1, 5, 20):
    b = fit_har(x, lag, split)
    days = np.arange(split, len(x) - lag)
    actual = x[days + lag]
    last = x[days]

    har = np.array([averages(x, t) @ b for t in days])
    rough = np.array([rough_forecast(x, t, lag, H) for t in days])

    print("days ahead:", lag)
    for name, guess in (("last value", last), ("HAR", har), ("rough", rough)):
        print(" ", name, round(np.mean((actual - guess)**2), 3))