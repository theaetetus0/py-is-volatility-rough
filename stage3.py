import matplotlib.pyplot as plt
from data import load, log_vol
from roughness import hurst

x = log_vol(load())
print("days: ", len(x))
print("estimated H: ", round(hurst(x.to_numpy()), 2))

x.plot(title = "S&P 500 log volatility")
plt.savefig("log_vol.png", dpi=150)
plt.show()