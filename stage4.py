import numpy as np
from data import load, log_vol
from fbm import fbm_fast
from roughness import hurst, m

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

clean, noisy = [], []
for _ in range(20):
        true = nu * fbm_fast(5030, 0.5, rng)
        error = error_size * rng.standard_normal(len(true))
        clean.append(hurst(true))
        noisy.append(hurst(true + error))

print("without error:", round(np.mean(clean), 2))
print("with error:", round(np.mean(noisy), 2))