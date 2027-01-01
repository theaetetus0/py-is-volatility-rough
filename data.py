import numpy as np

def load():
    from arch.data import sp500
    return sp500.load()

def log_vol(df):
    hl = np.log(df["High"] / df["Low"])
    co = np.log(df["Close"] / df["Open"])
    var = (0.5 * hl**2) - ( (2 * np.log(2) - 1) * co**2 )
    var = var[var > 0]
    return 0.5 * np.log(var)