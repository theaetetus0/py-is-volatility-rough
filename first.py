import numpy as np
from arch.data import sp500

df = sp500.load()

# daily returns
r = np.log(df["Close"]).diff().dropna()

# volatility
daily = r.std()
print("daily volatility: ", round(daily, 4))
print("annual volatility: ", round(daily * np.sqrt(252), 3))

for year in (2005, 2008, 2017):
    v = r[r.index.year == year].std() * np.sqrt(252)
    print(year, round(v, 3))

# volatility clustering
print("returns, one day apart: ", round(r.autocorr(1), 2))
print("return sizes, one day apart: ", round(r.abs().autocorr(1), 2))
print("return sizes, 20 days apart: ", round(r.abs().autocorr(20), 2))