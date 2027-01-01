# Is Volatility Rough?

A Python study of one question: **is stock market volatility really rough, or
does it only look rough because it's measured with error?**

The S&P 500 gives a Hurst exponent `H` of 0.07, which looks very rough. However,
simulated volatility with a true `H` of 0.5 measures as 0.12 once measurement
error is added, so this estimate can't settle the question. The rough model is
still useful for forecasting. It clearly beats assuming that nothing changes,
and it does about as well as HAR, a standard model.

## Background

Volatility is the typical size of a price move. It changes from day to day,
and those changes trace out a path. How jagged that path is can be described
by one number, the Hurst exponent `H`:

| Value of H | What the path looks like |
|------------|--------------------------|
| `H < 0.5` | Rough: up moves tend to be followed by down moves |
| `H = 0.5` | Ordinary Brownian motion |
| `H > 0.5` | Smoother: moves tend to continue |

In 2014, Gatheral, Jaisson and Rosenbaum estimated that log volatility has an
`H` of around 0.1, far rougher than older models assumed. Cont and Das later
argued that this roughness comes from estimation error, not from volatility
itself.

The two are hard to tell apart because volatility can't be observed directly.
It has to be estimated from prices, and the error in those estimates makes any
path look more jagged than it is.

## Progress

| Stage | What it adds | Status |
|-------|--------------|--------|
| 1. Simulator | Random paths with a known `H` (fractional Brownian motion) | Done |
| 2. Estimator | Measures `H`, checked on simulated paths where the answer is known | Done |
| 3. Real data | Estimates `H` for the S&P 500 | Done |
| 4. Noise test | Checks whether measurement error alone could explain the result | Done |
| 5. Forecasts | Compares a rough volatility forecast with simpler models | Done |

## How it works

1. **Simulate.** Generate paths in two ways: a simple method (Cholesky) and a
   fast one that uses the FFT (Davies-Harte). Each one checks the other.
2. **Estimate.** Over a gap of Δ days, a typical move has size Δᴴ. Plotting
   the average squared move against Δ on log scales gives a line with slope
   2H, so fitting the line gives `H`.
3. **Measure.** Estimate each day's S&P 500 volatility from its open, high,
   low and close prices with the Garman-Klass formula, then estimate `H`.
4. **Test for noise.** Simulate log volatility that is *not* rough, add
   measurement error of a realistic size, and see what `H` comes out.
   Optionally, repeat the estimate with an error term in the fit (not done yet).
5. **Forecast.** Predict volatility 1, 5 and 20 days ahead with the rough
   model. Compare it with HAR, a standard regression on daily, weekly and
   monthly averages, and with assuming that nothing changes. Models are fitted
   on the earlier years and scored on the later ones, so no forecast uses
   future data.

## Data

Daily S&P 500 prices from January 1999 to December 2018 (5,031 trading days).
They come with the `arch` package, so there's nothing to download separately.

## Getting started

Developed with Python 3.12 on Ubuntu under WSL2.

```sh
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Each stage gets its own script. Stage 1 checks that the simulated paths spread
out as much as theory predicts, so every ratio it prints should be close to 1:

```sh
python stage1.py
```

To compare the two simulation methods, run `compare.py` for their accuracy and
speed, or `plot_paths.py` to plot example paths.

Stage 2 estimates `H` from simulated paths of 5,000 steps, using gaps of 1 to
30 steps:

```sh
python stage2.py
```

The estimates should be close to the true values:

| True H | Estimated H |
|--------|-------------|
| 0.1 | 0.09 |
| 0.3 | 0.31 |
| 0.5 | 0.52 |
| 0.7 | 0.68 |

Stage 3 estimates `H` for the S&P 500 and plots its log volatility:

```sh
python stage3.py
```

It gives `H` = 0.07 over 5,031 trading days, far below the 0.5 of ordinary
Brownian motion. Measurement error also lowers the estimate, which stage 4 tests.

![S&P 500 log volatility, 1999 to 2018](log_vol.png)

Stage 4 adds measurement error to simulated log volatility with a true `H` of
0.5, then estimates `H`:

```sh
python stage4.py
```

The error size (0.27) comes from applying the Garman-Klass formula to simulated
days with known volatility. The daily change size (0.07) comes from the S&P 500
data, assuming `H` = 0.5. Simulated results are averages over 20 paths:

| Path | True H | Estimated H |
|------|--------|-------------|
| Simulated, without error | 0.5 | 0.50 |
| Simulated, with error | 0.5 | 0.12 |
| S&P 500 | Unknown | 0.07 |

To plot the average squared change at each gap, run `plot_noise.py`:

![Average squared change against lag for the S&P 500 and for simulated paths with and without measurement error](noise.png)

The slope of each line is 2H, so a flatter line looks rougher. Error adds about
the same amount at every gap, which flattens the green line into the orange one.

The S&P 500 estimate is therefore unreliable, because measurement error alone
can turn a true `H` of 0.5 into 0.12. However, this does not fully explain the
result. The real data has a slightly lower `H` and larger changes at every gap,
which could come from real roughness or from larger errors in real prices.

Stage 5 forecasts log volatility 1, 5 and 20 days ahead:

```sh
python stage5.py
```

The models are fitted on the first 2,500 days and scored on the rest (December
2008 to December 2018). The table shows the mean squared error, where lower is
better:

| Days ahead | Last value | HAR | Rough |
|------------|------------|-----|-------|
| 1 | 0.249 | 0.175 | 0.170 |
| 5 | 0.330 | 0.216 | 0.214 |
| 20 | 0.413 | 0.266 | 0.265 |

The rough forecast clearly beats the last value, with an error 32% lower at 1
day ahead. It is nearly tied with HAR, and the gaps are too small to call a
winner without a further test. The rough model is simpler, though, because it
uses one fitted number (`H`) while HAR fits four for each horizon.

To plot the 1-day forecasts over the last 250 days, run `plot_forecast.py`:

![Actual S&P 500 log volatility over the last 250 days with the rough and HAR forecasts](forecast.png)

Both forecasts follow the general level of volatility. They miss the sharpest
spikes because they only use past days, so they react after a jump has happened.

## Files

| File | Purpose |
|------|---------|
| `fbm.py` | Simulates fractional Brownian motion in two ways |
| `stage1.py` | Checks the spread of the simulated paths against theory |
| `roughness.py` | Estimates `H` from a path |
| `stage2.py` | Checks the estimator on paths with a known `H` |
| `data.py` | Loads the S&P 500 prices and estimates each day's log volatility |
| `stage3.py` | Estimates `H` for the S&P 500 and plots its log volatility |
| `stage4.py` | Tests whether measurement error alone can make `H` look low |
| `plot_noise.py` | Plots the stage 4 result next to the S&P 500 |
| `forecast.py` | Makes the rough and HAR forecasts |
| `stage5.py` | Compares the forecast errors at 1, 5 and 20 days ahead |
| `plot_forecast.py` | Plots the 1-day forecasts against actual volatility |
| `compare.py` | Compares the accuracy and speed of the two methods |
| `plot_paths.py` | Plots example paths for three values of `H` |
| `first.py` | A first look at S&P 500 returns and their volatility |
| `requirements.txt` | The Python packages used, with exact versions |

## Limitations

- Daily prices give a noisy estimate of volatility. Prices recorded every few
  minutes would be more accurate, but that data usually isn't free.
- The data covers one index and ends in 2018.

## References

- Gatheral, Jaisson and Rosenbaum (2014),
  [Volatility is rough](https://arxiv.org/abs/1410.3394)
- Cont and Das,
  [Rough volatility: fact or artefact?](https://arxiv.org/abs/2203.13820)
