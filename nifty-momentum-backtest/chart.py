import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
c = pd.read_csv("output/equity_curves.csv", index_col=0, parse_dates=True)
cols = {"Momentum top 10": "#257de0", "Momentum + 200-DMA filter": "#f47230",
        "Equal-weight Nifty 50 stocks": "#00b894", "Nifty 50 index": "#f2a600"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, ax = plt.subplots(figsize=(10, 5.2), dpi=150)
for k, col in cols.items():
    ax.plot(c.index, c[k] / 100, color=col, lw=2, label=k)
    ax.annotate(f"{c[k].iloc[-1]/100:.1f}x", (c.index[-1], c[k].iloc[-1]/100), xytext=(6, 0),
                textcoords="offset points", va="center", fontsize=9, color="#333333")
ax.set_yscale("log")
ax.set_yticks([1, 2, 4, 8, 12]); ax.set_yticklabels(["1x", "2x", "4x", "8x", "12x"])
ax.set_title("Growth of ₹1, Jan 2015 – Dec 2026 (log scale, after 0.2% trading costs)", loc="left", fontsize=12, fontweight="bold")
ax.set_ylabel("Value of ₹1 invested")
for s in ["top", "right"]: ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#999999"); ax.spines["bottom"].set_color("#999999")
ax.grid(axis="y", color="#e5e5e5", lw=0.8)
ax.legend(frameon=False, loc="upper left")
ax.set_xlim(c.index[0], c.index[-1] + pd.Timedelta(days=200))
fig.text(0.01, 0.01, "Data: NSE end-of-day prices via eod2_data (price only, no dividends). Universe = today's Nifty 50, so results carry survivorship bias.",
         fontsize=7.5, color="#666666")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("output/equity_curves.png")
