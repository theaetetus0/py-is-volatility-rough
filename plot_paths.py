import numpy as np
import matplotlib.pyplot as plt
from fbm import fbm_cholesky, fbm_fast

rng = np.random.default_rng(0)
fig, axes = plt.subplots(3, 2, figsize=(10, 7), sharex=True)

for row, H in enumerate((0.1, 0.5, 0.8)):
    for col, f in enumerate((fbm_cholesky, fbm_fast)):
        ax = axes[row, col]
        ax.plot(f(1000, H, rng), linewidth=1)
        ax.set_title(f"{f.__name__}, H = {H}")

fig.supxlabel("Time step")
plt.tight_layout()
plt.savefig("paths.png", dpi=150)
plt.show()