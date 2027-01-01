# Is Volatility Rough?

A Python study of one question: **is stock market volatility really rough, or
does it only look rough because it's measured with error?**

**This is a work in progress.** The path simulator is done and checked against
theory, and the estimator recovers `H` closely on simulated paths. On the S&P
500 it gives `H` = 0.07, which looks very rough, but the test for measurement
error is still to come, so this doesn't settle the question yet.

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
| 4. Noise test | Checks whether measurement error alone could explain the result | Next |
| 5. Forecasts | Compares a rough volatility forecast with simpler models | Planned |

## How it will work

1. **Simulate.** Generate paths in two ways: a simple method (Cholesky) and a
   fast one that uses the FFT (Davies-Harte). Each one checks the other.
2. **Estimate.** Over a gap of Δ days, a typical move has size Δᴴ. Plotting
   the average squared move against Δ on log scales gives a line with slope
   2H, so fitting the line gives `H`.
3. **Measure.** Estimate each day's S&P 500 volatility from its open, high,
   low and close prices with the Garman-Klass formula, then estimate `H`.
4. **Test for noise.** Simulate a market whose volatility is *not* rough,
   measure it exactly like the real data, and see what `H` comes out. Then
   repeat the estimate with a term for measurement error included in the fit.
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
Brownian motion. Measurement error also pushes the estimate down, so this alone
doesn't show that volatility is rough. Stage 4 will test that.

![S&P 500 log volatility, 1999 to 2018](log_vol.png)

## Files

| File | Purpose |
|------|---------|
| `fbm.py` | Simulates fractional Brownian motion in two ways |
| `stage1.py` | Checks the spread of the simulated paths against theory |
| `roughness.py` | Estimates `H` from a path |
| `stage2.py` | Checks the estimator on paths with a known `H` |
| `data.py` | Loads the S&P 500 prices and estimates each day's log volatility |
| `stage3.py` | Estimates `H` for the S&P 500 and plots its log volatility |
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
