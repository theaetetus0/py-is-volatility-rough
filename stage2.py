import numpy as np
from fbm import fbm_fast
from roughness import hurst

rng = np.random.default_rng(0)
for H in (0.1, 0.3, 0.5, 0.7):
    path = fbm_fast(5000, H, rng)
    print("true H:", H , " estimate H:", round(hurst(path), 2))