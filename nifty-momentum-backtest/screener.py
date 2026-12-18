"""
Nifty 50 momentum screener + backtest
Souvik Mondal, Dec 2026

Each month-end:
  1. Score every Nifty 50 stock on 12-1 month momentum (return from 12 months
     ago to 1 month ago, skipping the latest month to avoid short-term reversal).
  2. Optional trend filter: only keep stocks trading above their 200-day average.
  3. Buy the top 10, equal weight, hold one month, repeat.
Costs: 0.20% per side on the value traded (brokerage + STT + impact, rough).
Benchmarks: Nifty 50 index (price) and an equal-weight portfolio of the same 50 stocks.

Data: NSE end-of-day prices (split/bonus adjusted) from github.com/BennyThadikaran/eod2_data.
"""
import glob
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)

START = "2015-01-01"          # first rebalance; 2014 is used only for the look-back
TOP_N = 10
COST = 0.002                  # one-way cost per unit traded
RF = 0.065                    # risk-free rate for Sharpe (approx. Indian T-bill)

# Corporate actions that show up as fake one-day crashes in a price-only file:
# the shareholder received shares of the demerged company, so the "loss" is not real.
DEMERGERS = {"adanient": ["2015-06-03"], "tmpv": ["2025-10-14"]}


def load_prices():
    px = {}
    for f in sorted(glob.glob(os.path.join(DATA, "*.csv"))):
        name = os.path.basename(f)[:-4]
        if name == "nifty50_index":
            continue
        s = pd.read_csv(f, parse_dates=["Date"]).set_index("Date")["Close"]
        px[name.upper()] = s
    px = pd.DataFrame(px).sort_index()
    px = px[px.index >= "2013-06-01"]
    rets = px.pct_change(fill_method=None)
    for name, days in DEMERGERS.items():
        for d in days:
            rets.loc[pd.Timestamp(d), name.upper()] = 0.0
    # rebuild a clean total-price path from the corrected returns
    clean = (1 + rets.fillna(0)).cumprod() * px.bfill().iloc[0]
    clean[px.isna()] = np.nan
    idx = pd.read_csv(os.path.join(DATA, "nifty50_index.csv"), parse_dates=["Date"]).set_index("Date")["Close"]
    return clean, rets, idx.sort_index()


def month_ends(index):
    s = pd.Series(index, index=index)
    return s.groupby([index.year, index.month]).max().tolist()


def score(px, date, trend_filter):
    hist = px.loc[:date]
    if len(hist) < 260:
        return pd.Series(dtype=float)
    p_now_skip = hist.iloc[-22]          # ~1 month ago
    p_12m = hist.iloc[-253]              # ~12 months ago
    mom = p_now_skip / p_12m - 1
    mom = mom[hist.iloc[-253:].notna().all()]   # need a full year of history
    if trend_filter:
        ma200 = hist.iloc[-200:].mean()
        above = hist.iloc[-1] > ma200
        mom = mom[above.reindex(mom.index).fillna(False)]
    return mom.sort_values(ascending=False)


def backtest(px, rets, trend_filter):
    dates = [d for d in month_ends(px.index) if d >= pd.Timestamp(START)]
    w_prev = pd.Series(0.0, index=px.columns)
    daily = []
    picks_log = []
    turnover = []
    for i, d in enumerate(dates):
        ranked = score(px, d, trend_filter)
        chosen = list(ranked.index[:TOP_N])
        w = pd.Series(0.0, index=px.columns)
        if chosen:
            w[chosen] = 1.0 / len(chosen)
        traded = (w - w_prev).abs().sum()
        turnover.append(traded / 2)
        picks_log.append({"date": d.date(), "picks": ", ".join(chosen)})
        end = dates[i + 1] if i + 1 < len(dates) else px.index[-1]
        period = rets.loc[(rets.index > d) & (rets.index <= end), :].fillna(0)
        if period.empty:
            w_prev = w
            continue
        # buy-and-hold inside the month: weights drift with prices
        growth = (1 + period).cumprod()
        value = (growth * w).sum(axis=1)
        if w.sum() == 0:            # all cash (trend filter rejected everything)
            value = pd.Series(1.0, index=period.index)
        port = value.pct_change().fillna(value.iloc[0] - 1)
        port.iloc[0] -= traded * COST
        daily.append(port)
        w_prev = (growth.iloc[-1] * w) / max((growth.iloc[-1] * w).sum(), 1e-12) if w.sum() else w
    return pd.concat(daily), pd.DataFrame(picks_log), float(np.mean(turnover))


def equal_weight(px, rets):
    """Equal weight across all stocks available that month, rebalanced monthly, same costs."""
    dates = [d for d in month_ends(px.index) if d >= pd.Timestamp(START)]
    out = []
    for i, d in enumerate(dates):
        avail = px.loc[:d].iloc[-1].dropna().index
        w = pd.Series(1.0 / len(avail), index=avail)
        end = dates[i + 1] if i + 1 < len(dates) else px.index[-1]
        period = rets.loc[(rets.index > d) & (rets.index <= end), avail].fillna(0)
        if period.empty:
            continue
        value = ((1 + period).cumprod() * w).sum(axis=1)
        port = value.pct_change().fillna(value.iloc[0] - 1)
        port.iloc[0] -= 0.05 * COST * 2       # light rebalancing trades only
        out.append(port)
    return pd.concat(out)


def stats(r):
    r = r.dropna()
    years = (r.index[-1] - r.index[0]).days / 365.25
    curve = (1 + r).cumprod()
    cagr = curve.iloc[-1] ** (1 / years) - 1
    vol = r.std() * np.sqrt(252)
    dd = (curve / curve.cummax() - 1).min()
    monthly = (1 + r).resample("ME").prod() - 1
    return {
        "CAGR": cagr,
        "Volatility": vol,
        "Sharpe (rf 6.5%)": (cagr - RF) / vol,
        "Max drawdown": dd,
        "Best month": monthly.max(),
        "Worst month": monthly.min(),
        "Growth of ₹1 lakh": 100000 * curve.iloc[-1],
    }


def main():
    px, rets, idx = load_prices()
    mom, picks_mom, to_mom = backtest(px, rets, trend_filter=False)
    momf, picks_f, to_f = backtest(px, rets, trend_filter=True)
    ew = equal_weight(px, rets)
    nifty = idx.pct_change().reindex(mom.index).fillna(0)

    results = pd.DataFrame({
        "Momentum top 10": stats(mom),
        "Momentum + 200-DMA filter": stats(momf),
        "Equal-weight Nifty 50 stocks": stats(ew.reindex(mom.index).fillna(0)),
        "Nifty 50 index": stats(nifty),
    }).T
    results["Avg monthly turnover"] = [to_mom, to_f, np.nan, np.nan]
    results.round(4).to_csv(os.path.join(OUT, "backtest_summary.csv"))

    curves = pd.DataFrame({
        "Momentum top 10": (1 + mom).cumprod(),
        "Momentum + 200-DMA filter": (1 + momf).cumprod(),
        "Equal-weight Nifty 50 stocks": (1 + ew.reindex(mom.index).fillna(0)).cumprod(),
        "Nifty 50 index": (1 + nifty).cumprod(),
    }) * 100
    curves.to_csv(os.path.join(OUT, "equity_curves.csv"))

    yearly = (1 + pd.DataFrame({
        "Momentum top 10": mom, "Momentum + 200-DMA": momf,
        "Equal-weight": ew.reindex(mom.index).fillna(0), "Nifty 50": nifty,
    })).resample("YE").prod() - 1
    yearly.index = yearly.index.year
    yearly.round(4).to_csv(os.path.join(OUT, "yearly_returns.csv"))

    picks_f.to_csv(os.path.join(OUT, "monthly_picks.csv"), index=False)

    # today's screen
    last = px.index[-1]
    today = score(px, last, trend_filter=True).head(TOP_N)
    ma200 = px.iloc[-200:].mean()
    screen = pd.DataFrame({
        "12-1 month momentum": today,
        "Last close": px.iloc[-1][today.index],
        "% above 200-DMA": (px.iloc[-1][today.index] / ma200[today.index] - 1),
    })
    screen.index.name = f"Top {TOP_N} as of {last.date()}"
    screen.round(4).to_csv(os.path.join(OUT, "current_screen.csv"))

    pd.set_option("display.width", 200)
    print(results.round(3))
    print(yearly.round(3))
    print(screen.round(3))
    return results, curves, yearly, screen


if __name__ == "__main__":
    main()
