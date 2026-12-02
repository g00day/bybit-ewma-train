# EWMA Volatility Model Calibration

A tool for calibrating the decay parameter λ (lambda) in an Exponentially Weighted Moving Average (EWMA) volatility model using historical cryptocurrency market data.

## Overview

The project fetches historical candlestick data (klines) from the **Bybit public API**, computes logarithmic returns, and estimates the optimal decay factor λ via Maximum Likelihood Estimation (MLE).

### Key Features
* Fetches market data from the Bybit public API (defaults to `linear` perpetual futures for `BTCUSDT`).
* Calculates logarithmic returns from raw kline data.
* Visualizes the return distribution.
* Optimizes the \(\lambda \in [0.01, 0.999]\) parameter using `scipy.optimize.minimize_scalar`.

## Mathematical Model

The variance at time step t is computed recursively (moving from older to newer observations, as the fetched series is ordered from newest to oldest):

\[\sigma_t^2 = \lambda \sigma_{t+1}^2 + (1 - \lambda) r_{t+1}^2\]

where:
* \(\sigma_t^2\) is the variance estimate at step t;
* \(r_{t+1}\) is the logarithmic return;
* λ is the decay factor;
* σ₀² (`zero_variance`) is the initial variance computed over the `burn_in_period`.

The optimal λ is found by maximizing the log-likelihood function under a normal return assumption:

\[\mathcal{L}(\lambda) = -\frac{1}{2} \sum_{t} \left( \ln(\sigma_t^2) + \frac{r_t^2}{\sigma_t^2} \right)\]

## Project Structure

* `main.py` — Entry point: configures parameters, fetches data from the Bybit API, runs training, and outputs the optimal λ.
* `train.py` — Contains the `TrainEWMA` class implementing recursive EWMA variance calculation, log-likelihood evaluation, distribution plotting, and optimization.
* `raw_data_processor.py` — Handles raw kline preprocessing and logarithmic return calculation (`RawDataProcessor`).
* `datafetchers/` — Package responsible for interacting with the Bybit public API (`CrossMarketDataFetcher`, `ConnectionSettings`).

## Requirements

Python 3.8+ and the following core packages are required:

```bash
pip install numpy scipy matplotlib
```
*(Ensure any additional HTTP/API dependencies required by `datafetchers`, such as `requests` or `pybit`, are also installed.)*

## Usage

1. Adjust the configuration constants in `main.py` if needed:
   * `SYMBOL` — Trading pair (default: `"BTCUSDT"`).
   * `TIMEFRAME` — Candlestick interval in minutes (default: `"60"` for 1-hour candles).
   * `MARKET_TYPE` — Bybit market category (default: `"linear"`).
   * `TRAIN_PERIOD` — Number of candles used for training (default: `336`, i.e., 2 weeks of hourly data).
   * `BURN_IN_PERIOD` — Number of initial candles used to estimate Var₀ (default: `24`).

2. Run the script:

```bash
python main.py
```

3. The script will display a histogram of the return distribution and print the calibrated λ to the console:

```text
Optimal lambda: 0.9792850717610502
```
