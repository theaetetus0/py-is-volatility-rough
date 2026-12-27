import numpy as np
from fbm import fbm_fast

rng = np.random.default_rng(0)
for H in (0.1, 0.5, 0.8):
    ends = [fbm_fast(200, H, rng)[-1] for _ in range(4000)]
    print(H, "variance / theory:", round(np.var(ends) / 200**(2*H), 2))