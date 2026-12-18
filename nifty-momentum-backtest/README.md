# Nifty 50 Momentum Screener & Backtest (Python)

Does buying the Nifty 50 stocks that went up most over the past year beat the market? This project screens all 50 stocks every month, holds the top 10, and tests the rule on 12 years of NSE data with trading costs included.

## The rule
At each month-end:
1. Score each stock on **12-1 month momentum**: its return from 12 months ago to 1 month ago. The latest month is skipped because very recent winners tend to reverse briefly.
2. *(Variant)* Keep only stocks trading above their **200-day moving average**.
3. Buy the **top 10 at equal weight**, hold for a month, and repeat. Each trade costs **0.20% per side**.

## Results, Jan 2015 – Dec 2026 (price returns, after costs)

| | CAGR | Volatility | Sharpe (rf 6.5%) | Max drawdown | ₹1 lakh became |
|---|---|---|---|---|---|
| **Momentum top 10** | **22.5%** | 20.8% | **0.77** | –44% | ₹11.0 lakh |
| Momentum + 200-DMA filter | 19.1% | 20.5% | 0.62 | –44% | ₹8.0 lakh |
| Equal-weight, same 50 stocks | 16.8% | 16.5% | 0.63 | –38% | ₹6.3 lakh |
| Nifty 50 index | 9.5% | 16.1% | 0.18 | –38% | ₹2.9 lakh |

| Year | 2017 | 2018 | 2020 | 2021 | 2023 | 2024 | 2025 | 2026 YTD |
|---|---|---|---|---|---|---|---|---|
| Momentum top 10 | 71.6% | –2.0% | 15.3% | 61.2% | 50.2% | 48.9% | 7.3% | –4.2% |
| Equal-weight | 39.8% | –1.3% | 27.3% | 47.6% | 38.2% | 19.5% | 13.0% | 2.7% |

## What I learned
- **Compare against the right benchmark.** The equal-weight portfolio of the *same* 50 stocks beat the index by ~7 points a year. That gap is mostly **survivorship bias**: today's Nifty 50 is, by construction, the companies that did well. So the fair test is momentum vs equal-weight, where momentum wins by **~5.7 points a year** with a higher Sharpe ratio (0.77 vs 0.63).
- **The edge costs you something.** Momentum had a deeper drawdown (–44% in the Covid crash) and lags at turning points: it fell behind in 2020 and again in 2025–26, when last year's winners stalled.
- **The "safety" filter didn't help here.** The 200-day filter reduced returns and didn't reduce the worst drawdown, because the March 2020 crash happened faster than a monthly rule can react.
- **Turnover is moderate**, about 25% of the portfolio a month, so costs take ~1.2% a year.

## Today's screen (as of 4 Dec 2026, with the 200-DMA filter)
ADANIPORTS, BSE, TITAN, TECHM, APOLLOHOSP, JSWSTEEL, GRASIM, ETERNAL, DRREDDY, KOTAKBANK. See `output/current_screen.csv`. This is the output of a mechanical rule, **not a recommendation**.

## Run it
```bash
pip install pandas numpy matplotlib
python download_data.py   # NSE daily prices from eod2_data (~50 files)
python screener.py        # backtest + today's screen -> output/
python chart.py           # growth chart -> output/equity_curves.png
```

## Data and caveats
- Prices: NSE end-of-day data, adjusted for splits and bonuses, from [eod2_data](https://github.com/BennyThadikaran/eod2_data). **Dividends are not included** in either the strategy or the index.
- Two demergers show up as fake one-day crashes in price-only data: Adani Enterprises (Jun 2015) and Tata Motors (Oct 2025). I set those days to 0%.
- **Survivorship bias:** the universe is today's Nifty 50, not the index as it was each year. A proper test would use point-in-time constituents.
- Costs are a flat 0.2% per side. Taxes (STCG) are ignored.
- This is a learning project, not investment advice.

*Souvik Mondal · B.E. Civil (Finance minor), BITS Pilani*
