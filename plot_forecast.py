import numpy as np
import matplotlib.pyplot as plt
from data import load, log_vol
from forecast import rough_forecast, averages, fit_har
from roughness import hurst

# plot over the last 250 test days

x = log_vol(load()).to_numpy()
split = 2500    # split for train before, we test after
H = hurst(x[:split])    # training days only

lag = 1
b = fit_har(x, lag, split)
days = np.arange(split, len(x) - lag)
actual = x[days + lag]
last = x[days]

har = np.array([averages(x, t) @ b for t in days])
rough = np.array([rough_forecast(x, t, lag, H) for t in days])

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(days[-250:] + lag, actual[-250:], color="tab:blue", label="Actual")
ax.plot(days[-250:] + lag, rough[-250:], color="tab:orange", label="Rough forecast")
ax.plot(days[-250:] + lag, har[-250:], color="tab:green", label="HAR forecast")

ax.set_title("Both forecasts follow volatility but miss the sharpest spikes")
ax.set_xlabel("Trading day (last 250 test days)")
ax.set_ylabel("Log volatility")
ax.legend()
plt.tight_layout()
plt.savefig("forecast.png", dpi=150)
plt.show()