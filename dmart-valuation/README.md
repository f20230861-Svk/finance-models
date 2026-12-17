# DMart (Avenue Supermarts): a great business priced for perfection

*Independent valuation exercise · Souvik Mondal, B.E. Civil + Minor in Finance, BITS Pilani · December 2026 · not investment advice*

**Share price:** ₹3,538 (16 Dec 2026) · **Market cap:** ₹2.31 lakh crore · **EV / TTM EBITDA:** 41.8x · **P/E:** 74x

## The question

DMart is India's most consistent retailer: 518 stores, about ₹74,000 crore of revenue over the last twelve months, almost no debt and a profit every year.
The stock still trades at about 74 times earnings. **What do you have to believe to pay ₹3,538 a share?**

## Answer in one table

| Method | Value per share | vs price |
|---|---|---|
| DCF – Bear (60 stores a year, 7.0% margin) | ₹627 | −82% |
| DCF – Base (80–90 stores a year, 7.5% margin, 11.75% WACC) | ₹851 | −76% |
| DCF – Bull (100 stores a year, 8.5% margin, ~17% revenue CAGR) | ₹1,494 | −58% |
| **DCF – Market-implied** (Bull operations + 10% WACC + 7% perpetual growth + 25% return on new capital + 15-year fade) | **₹3,680** | **+4%** |
| Comps – peer median EV/EBITDA (20.3x) | ₹1,708 | −52% |
| Comps – Trent's EV/EBITDA (41.6x) | ₹3,521 | −0% |
| Comps – peer median P/E (50.7x) | ₹2,424 | −32% |

**My view:** today's price only works if almost everything goes right at once. The business can roughly triple its store count *and* lift margins, and the stock would still need a 10% discount rate and 7% growth forever to be fairly valued. I would rate it **expensive: a great company, but not a margin of safety at this price.**

## How the model works

Revenue is built from stores, the way DMart actually grows:

- **Revenue = average stores × revenue per store.** In FY26 a store did about ₹150 crore of sales on average.
- **Stores:** 500 at March 2026 (85 added, a record), 518 by September 2026. Base case: 80 in FY27, then 75–90 a year, reaching ~1,330 stores by FY36.
- **Revenue per store:** flat in FY27, because new stores open below mature productivity (H1 FY27 revenue grew ~18%, about the same as store growth), then +2.5% a year.
- **Margin:** EBITDA margin 7.4% in FY27, 7.5% after. FY26 was 7.5%, and Q2 FY27 slipped to 7.1%.
- **Cash flow:** each new store costs ~₹45 crore, because DMart owns most of its stores (FY26 cash capex was ₹4,113 crore for 85 stores). Add maintenance capex of 0.5% of revenue and working capital of 5% of revenue.
- **Three stages:** 10 explicit years (FY27–FY36), then 10 years in which growth fades to terminal growth with reinvestment = growth ÷ return on capital, then a terminal value.
- **Discount rate:** cost of equity 6.5% + 0.75 × 7% = 11.75%. DMart has almost no debt, so WACC ≈ cost of equity. Leases count as debt because EBITDA is after Ind AS 116.

The base-case sensitivity shows the gap is not about one assumption:

| WACC ↓ / terminal growth → | 5.0% | 6.0% | 7.0% |
|---|---|---|---|
| 10.0% | ₹1,218 | ₹1,339 | ₹1,534 |
| 11.0% | ₹957 | ₹1,018 | ₹1,105 |
| 11.75% | ₹814 | ₹851 | ₹902 |
| 12.5% | ₹701 | ₹725 | ₹755 |

Even at a 10% WACC and 7% perpetual growth, the base operating case is worth less than half the share price.

## Why the market pays up, and what would prove me wrong

- **Track record.** Revenue grew from ₹31,000 crore (FY22) to ₹68,800 crore (FY26) with a profit every year, an AAA rating and a debt-to-equity ratio of 0.03. Investors pay for that certainty, and broker targets in late 2026 sat around ₹4,200–5,200.
- **Store-opening runway.** The company targets ~15% annual store growth. If DMart sustains 100+ stores a year for 15–20 years, not 10, the value rises sharply.
- **Like-for-like growth is recovering.** Same-store growth for stores at least two years old was 9.5% in Q2 FY27, against 6.8% a year earlier.

## Risks I would watch

- **Quick commerce.** Blinkit, Zepto and Instamart take high-frequency urban baskets. Brokers note store throughput barely rose in FY26 (revenue per store +~1%) and DMart's FY26 like-for-like growth slowed to 8.1%.
- **Margins.** Faster store openings and price competition pushed Q2 FY27 EBITDA margin down to 7.1% from 7.3%.
- **Cash.** Record openings turned free cash flow negative (−₹646 crore in FY26) and borrowings rose to ₹2,425 crore including leases. Expansion is no longer fully self-funded.
- **Peers.** Apart from Trent, the listed peers (Vishal Mega Mart, V-Mart) trade at 14–20x EBITDA. DMart's 42x leaves little room if growth slows.

**Metrics to track each quarter:** stores added, revenue per square foot, like-for-like growth, EBITDA margin, free cash flow and net debt.

## Files

- `build_model.py`: generates `DMart_Valuation_Model.xlsx` (run `pip install openpyxl && python build_model.py`). The workbook has Summary, Historicals, Comps and four DCF sheets (Base, Bear, Bull, Market-implied). Every formula is live, inputs are blue, and the Base sheet has a WACC × terminal-growth grid.

## Sources

Financials and peer prices: screener.in consolidated pages for DMART, TRENT, VMM and VMART (accessed 16–17 Dec 2026). Store counts, margins and like-for-like growth: Avenue Supermarts' Q4 FY26 and Q2 FY27 results as reported by the press (October 2026). Cash balance: stockanalysis.com. All assumptions are my own.
