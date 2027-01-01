import numpy as np
import matplotlib.pyplot as plt
from data import load, log_vol
from fbm import fbm_fast
from roughness import LAGS, m

rng = np.random.default_rng(1)

errors = []
for _ in range(5000):                                   # 5000 fake days
    steps = rng.standard_normal(390) / np.sqrt(390)     # 390 minutes, true volatility 1
    path = np.concatenate([[0.0], np.cumsum(steps)])
    hl = path.max() - path.min()
    co = path[-1] - path[0]
    var = (0.5 * hl**2) - ( (2 * np.log(2) - 1) * co**2 )
    errors.append(0.5 * np.log(var))
error_size = np.std(errors)
print("size of the error:", round(error_size, 2))

x = log_vol(load()).to_numpy()
nu = np.sqrt((m(x, 30) - m(x, 1)) / 29)
print("nu:", round(nu, 2))

def sizes(x):
    return [m(x, lag) for lag in LAGS]

clean, noisy = [], []
for _ in range(20):
        true = nu * fbm_fast(5030, 0.5, rng)
        error = error_size * rng.standard_normal(len(true))
        clean.append(sizes(true))
        noisy.append(sizes(true + error))

real = sizes(x)

fig, ax = plt.subplots(figsize=(8, 5))
ax.loglog(LAGS, real, marker="o", color="tab:blue", label="Real S&P 500, measured")
ax.loglog(LAGS, np.mean(noisy, axis=0), marker="s", color="tab:orange", label="Simulated H = 0.5, measured (with error)")
ax.loglog(LAGS, np.mean(clean, axis=0), marker="^", color="tab:green", label="Simulated H = 0.5, true values (without error)")
ax.set_xticks([1, 2, 5, 10, 20, 30], labels=["1", "2", "5", "10", "20", "30"])

ax.set_title("Measurement error makes a smoother path look rough")
ax.set_xlabel("Lag \u0394 in days (log scale)")
ax.set_ylabel("Average squared change (log scale)")
ax.legend()
plt.tight_layout()
plt.savefig("noise.png", dpi=150)
plt.show()