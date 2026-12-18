# Apollo Tyres – Credit Rating Analysis (practice rating rationale)

A self-built, rating-agency-style credit analysis of **Apollo Tyres Ltd** (consolidated, FY22–FY26), using public financials.
The workbook builds the ratios, compares Apollo with MRF, CEAT and JK Tyre, scores it on a simple rating grid, and stress-tests the result.

**My implied rating: AA+ band (weighted score 5.15 / 6).** That matches CRISIL's actual rating for Apollo (AA+/Stable, reaffirmed Dec 2025). I used the CRISIL rating only to check my result at the end, not as an input.

Files: [`Apollo_Tyres_Credit_Analysis.xlsx`](Apollo_Tyres_Credit_Analysis.xlsx). Blue cells are inputs taken from the sources, black cells are formulas, and yellow cells are assumptions you can change.

---

## Key numbers (₹ crore, consolidated)

| | FY22 | FY24 | FY26 |
|---|---|---|---|
| Revenue | 20,948 | 25,378 | 28,471 |
| EBITDA margin | 12.4% | 17.6% | 14.6% |
| Total debt | 7,061 | 4,905 | 3,675 |
| Debt / EBITDA | 2.7x | 1.1x | 0.9x |
| Interest cover (EBITDA / interest) | 5.6x | 8.5x | 10.0x |
| Gearing (debt / net worth) | 0.60x | 0.35x | 0.22x |
| CFO / debt | 30% | 70% | 100% |

## Credit strengths
- **Sustained deleveraging.** Debt has nearly halved since FY22 (₹7,061 cr → ₹3,675 cr), repaid from operating cash with no new equity raised (equity capital is unchanged at ₹64 cr). The interest bill fell from ₹551 cr (FY23) to ₹419 cr (FY26).
- **Strong cash generation.** In FY26, cash from operations (₹3,667 cr) covered total debt about 1.0x. Free cash flow stayed positive in all five years.
- **Scale and market position.** Apollo is the second-largest Indian tyre maker by revenue after MRF, with operations in India and Europe.

## Credit weaknesses
- **Margins move with raw-material prices.** EBITDA margin swung from 17.6% (FY24) to 13.8% (FY25) as natural-rubber and crude-linked costs rose. That volatility is the main risk to the metrics.
- **Slower growth.** Revenue grew only ~3% a year in FY24–FY25 before picking up to 9% in FY26.
- **Leverage still above MRF's.** MRF has less debt relative to EBITDA (0.65x) and higher interest cover (13x). CEAT and JK Tyre carry more leverage than Apollo.

## Stress test – how much room is there?
- Even with a **35% fall in EBITDA**, a return to FY22-type margins, Debt/EBITDA rises only to **1.4x**.
- EBITDA would have to fall **~65%** before Debt/EBITDA crosses 2.5x, a typical A-band level.
- The metrics weaken meaningfully only in a combined case: a **severe downturn plus a ₹6,000 cr debt-funded acquisition**, which takes Debt/EBITDA to 3.6x and interest cover to 3.0x (BBB-type).

## Rating sensitivities (my view)
- **Upward:** MRF-like leverage (Debt/EBITDA below 0.75x) together with steadier margins.
- **Downward:** a large debt-funded acquisition or capex programme, or margins staying below ~11% for several years.

## Method and caveats
- Data: consolidated statements from Screener.in (company filings), retrieved 17 Dec 2026. EBITDA is operating profit excluding other income.
- The scorecard is **my simplified grid**, loosely modelled on published rating-agency methodologies for manufacturers. The thresholds and weights are my assumptions, and they're editable in the workbook.
- This is a learning exercise, not a credit rating or investment advice.

*Souvik Mondal · B.E. Civil (Finance minor), BITS Pilani*
