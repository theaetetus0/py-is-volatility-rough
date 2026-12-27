import time
import numpy as np
from fbm import fbm_cov, fbm_cholesky, fbm_fast

rng = np.random.default_rng(0)
n, H = 50, 0.1
C = fbm_cov(n, H)

for f in (fbm_cholesky, fbm_fast):
    X = np.array([f(n, H, rng)[1:] for _ in range(20000)])
    est = X.T @ X / len(X)
    print(f.__name__, "biggest error:", round(np.abs(est - C).max(), 3))

for f in (fbm_cholesky, fbm_fast):
    start = time.perf_counter()
    f(3000, H, rng)
    print(f.__name__, "seconds:", round(time.perf_counter() - start, 4))