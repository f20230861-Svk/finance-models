from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.comments import Comment

wb = Workbook()
F = lambda **k: Font(name="Arial", size=k.pop("size", 9), **k)
BLUE, GREEN = "0000FF", "008000"
NAVY = PatternFill("solid", fgColor="203864"); SUB = PatternFill("solid", fgColor="D9E1F2"); YEL = PatternFill("solid", fgColor="FFFF00")
thin = Side(style="thin", color="BFBFBF")
CR = '#,##0;(#,##0);"-"'; CR1 = '#,##0.0;(#,##0.0);"-"'; PCT = '0.0%;(0.0%);"-"'; MULT = '0.0"x"'; RS = '"₹"#,##0'
SRC_S = "Source: screener.in consolidated financials for Avenue Supermarts (DMART), accessed 17 Dec 2026"

def title(ws, t, sub):
    ws["A1"] = t; ws["A1"].font = F(size=13, bold=True, color="203864")
    ws["A2"] = sub; ws["A2"].font = F(italic=True, color="666666")
def bar(ws, r, text, ncol=13):
    for c in range(1, ncol + 1): ws.cell(r, c).fill = NAVY
    ws.cell(r, 1, text).font = F(bold=True, color="FFFFFF", size=10)
def put(ws, r, c, v, fmt=None, inp=False, link=False, bold=False, note=None):
    cell = ws.cell(r, c, v)
    cell.font = F(color=BLUE if inp else (GREEN if link else "000000"), bold=bold)
    if fmt: cell.number_format = fmt
    if note: cell.comment = Comment(note, "Souvik")
    return cell

# ---------------- Historicals ----------------
H = wb.active; H.title = "Historicals"
title(H, "Avenue Supermarts (DMart) – historical financials (₹ crore, consolidated)", SRC_S)
yrs = ["FY22", "FY23", "FY24", "FY25", "FY26", "TTM Sep-26"]
data = {
 "Revenue": [30976, 42840, 50789, 59358, 68821, 74223],
 "EBITDA (operating profit)": [2502, 3639, 4106, 4495, 5189, 5566],
 "Other income": [114, 128, 145, 117, 72, 74],
 "Interest": [54, 67, 58, 69, 142, 196],
 "Depreciation & amortisation": [498, 639, 731, 870, 1037, 1157],
 "Profit before tax": [2064, 3060, 3461, 3673, 4082, 4287],
 "Net profit": [1492, 2378, 2536, 2707, 2970, 3116],
 "Cash from operations": [1372, 2630, 2746, 2463, 3467, None],
 "Free cash flow (screener)": [-1017, 424, 24, -954, -646, None],
 "Borrowings (incl. lease liabilities)": [647, 643, 592, 820, 2425, None],
 "Shareholders' equity": [13678, 16078, 18698, 21428, 24464, None],
 "Net block + CWIP": [10389, 12169, 14350, 17305, 21390, None],
}
bar(H, 4, "₹ crore", 8)
for i, y in enumerate(yrs): put(H, 4, 3 + i, y, bold=True).font = F(bold=True, color="FFFFFF")
r = 5; rows = {}
for k, v in data.items():
    H.cell(r, 1, k).font = F()
    for i, x in enumerate(v):
        if x is not None: put(H, r, 3 + i, x, CR, inp=True)
    rows[k] = r; r += 1
r += 1; H.cell(r, 1, "Derived").font = F(bold=True); r += 1
def drow(label, fn, fmt, cols=range(6)):
    global r
    H.cell(r, 1, label).font = F()
    for i in cols: put(H, r, 3 + i, fn(L(3 + i)), fmt)
    rows[label] = r; r += 1
drow("Revenue growth", lambda c: f"=IF({c}{rows['Revenue']}=0,\"\",{c}{rows['Revenue']}/{chr(ord(c)-1)}{rows['Revenue']}-1)", PCT, range(1, 5))
drow("EBITDA margin", lambda c: f"={c}{rows['EBITDA (operating profit)']}/{c}{rows['Revenue']}", PCT)
drow("D&A as % of revenue", lambda c: f"={c}{rows['Depreciation & amortisation']}/{c}{rows['Revenue']}", PCT)
drow("Net margin", lambda c: f"={c}{rows['Net profit']}/{c}{rows['Revenue']}", PCT)
drow("Cash capex (CFO − FCF)", lambda c: f"={c}{rows['Cash from operations']}-{c}{rows['Free cash flow (screener)']}", CR, range(5))
drow("Capex as % of revenue", lambda c: f"={c}{rows['Cash capex (CFO − FCF)']}/{c}{rows['Revenue']}", PCT, range(5))
drow("Return on equity", lambda c: f"={c}{rows['Net profit']}/{c}{rows[chr(39)+'Shareholders'+chr(39)+' equity'] if False else rows['Shareholders'+chr(39)+' equity']}", PCT, range(5))
r += 1
H.cell(r, 1, "Stores at year end").font = F(); put(H, r, 6, 415, CR, inp=True, note="FY25 store count, company results"); put(H, r, 7, 500, CR, inp=True, note="FY26: 415 + 85 record additions; company results"); put(H, r, 8, 518, CR, inp=True, note="30 Sep 2026, Q2 FY27 results"); rows["Stores"] = r
H.cell(r, 2, "FY25 / FY26 / Sep-26").font = F(color="666666"); r += 2
notes = ["Notes:",
 "• Borrowings include Ind AS 116 lease liabilities; EBITDA is after Ind AS 116 (rent sits in depreciation and interest), so leases are treated as debt in the valuation.",
 "• Cash capex is derived as cash from operations minus screener's free cash flow (screener shows no separate capex line).",
 "• TTM = four quarters to Sep 2026. Q2 FY27: revenue +17.8% y/y, EBITDA margin 7.1% (7.3% a year earlier), 15 stores added (518 total).",
 "• FY26: 85 stores added (a record), like-for-like growth slowed to 8.1%; free cash flow turned negative as expansion stepped up."]
for t in notes: H.cell(r, 1, t).font = F(italic=t != "Notes:", bold=t == "Notes:"); r += 1
H.column_dimensions["A"].width = 36; H.column_dimensions["B"].width = 6
for c in range(3, 9): H.column_dimensions[L(c)].width = 11
H.freeze_panes = "C5"

# ---------------- DCF sheets ----------------
SCEN = {
 "Base": dict(add=[80, 90, 90, 90, 85, 85, 80, 80, 75, 75], g27=0.0, g=0.025, m27=0.074, m=0.075, rf=0.065, beta=0.75, erp=0.07, tg=0.06, roic2=0.20, roict=0.15,
              why="Store additions near company's ~15% target, flat FY27 sales per store (new-store dilution, matches +18% H1 growth), 7.5% EBITDA margin (FY26: 7.5%)."),
 "Bear": dict(add=[70] + [60] * 9, g27=0.0, g=0.015, m27=0.072, m=0.070, rf=0.065, beta=0.75, erp=0.07, tg=0.06, roic2=0.20, roict=0.15,
              why="Quick commerce keeps eating urban baskets: 60 stores a year, weak store productivity, margin slips to 7.0%."),
 "Bull": dict(add=[90] + [100] * 9, g27=0.0, g=0.05, m27=0.074, m=0.085, rf=0.065, beta=0.75, erp=0.07, tg=0.06, roic2=0.20, roict=0.15,
              why="100 stores a year, sales per store +5% a year, margin rises to 8.5% on scale: ~17% revenue CAGR for a decade."),
 "Market-implied": dict(add=[90] + [100] * 9, g27=0.0, g=0.05, m27=0.074, m=0.085, rf=0.0575, beta=0.60, erp=0.07, tg=0.07, roic2=0.25, roict=0.20, fade=15,
              why="What the share price needs: the Bull operating case PLUS a 10% discount rate, 7% growth forever, 25% returns on new capital and 15 years of fade."),
}
YR0 = 2027; N = 10
out = {}
def dcf_sheet(name, a):
    ws = wb.create_sheet(f"DCF {name}")
    fade = a.get("fade", 10)
    title(ws, f"DMart – three-stage DCF: {name} case (₹ crore)", a["why"])
    bar(ws, 4, "Assumptions (blue = input; change any of them)")
    A = {}
    def inp(label, val, fmt, key, note=None, formula=False, link=False):
        nonlocal_r = len(A) + 5
        ws.cell(nonlocal_r, 1, label).font = F()
        put(ws, nonlocal_r, 2, val, fmt, inp=not formula and not link, link=link, note=note)
        A[key] = f"$B${nonlocal_r}"
    inp("FY26 revenue", "=Historicals!G5", CR, "rev26", link=True)
    inp("Stores at end of FY25", "=Historicals!F" + str(rows["Stores"]), CR, "s25", link=True)
    inp("Stores at end of FY26", "=Historicals!G" + str(rows["Stores"]), CR, "s26", link=True)
    inp("FY26 revenue per average store", f"={A['rev26']}/(({A['s25']}+{A['s26']})/2)", CR1, "rps26", formula=True)
    inp("Growth in revenue per store, FY27", a["g27"], PCT, "g27", "New stores open below mature productivity; FY27 H1 revenue grew ~18%, in line with store growth alone.")
    inp("Growth in revenue per store, FY28–FY36", a["g"], PCT, "g", "Like-for-like growth (8–9.5% recently) net of dilution from younger stores.")
    inp("EBITDA margin, FY27", a["m27"], PCT, "m27", "H1 FY27 margin ~7.1–7.3%.")
    inp("EBITDA margin, FY28–FY36", a["m"], PCT, "m", "FY22–FY26 range 7.5%–8.5%.")
    inp("D&A as % of revenue", 0.016, PCT, "da", "FY26 1.5%, TTM 1.6%.")
    inp("Capex per new store, FY26 (₹ cr)", 45, CR1, "cps", "FY26 cash capex ₹4,113 cr for 85 stores ≈ ₹45 cr per store after maintenance; DMart mostly owns its stores.")
    inp("Annual inflation in store capex", 0.05, PCT, "cinf")
    inp("Maintenance capex as % of revenue", 0.005, PCT, "maint")
    inp("Net working capital as % of revenue", 0.05, PCT, "nwc", "Working-capital days ~18 (FY26): inventory ~37 days, payables ~8 days.")
    inp("Tax rate", 0.252, PCT, "tax", "Indian corporate tax rate under the new regime (25.17%).")
    inp("Risk-free rate (10-yr G-sec)", a["rf"], PCT, "rf")
    inp("Equity beta", a["beta"], '0.00', "beta")
    inp("Equity risk premium, India", a["erp"], PCT, "erp")
    inp("WACC (= cost of equity; DMart is almost debt-free)", f"={A['rf']}+{A['beta']}*{A['erp']}", PCT, "wacc", formula=True)
    inp("Terminal growth (nominal ₹)", a["tg"], PCT, "tg")
    inp("Return on new capital, fade stage", a["roic2"], PCT, "roic2", "FY26 ROCE 17%; reinvestment rate = growth ÷ return on capital.")
    inp("Return on new capital, terminal", a["roict"], PCT, "roict")
    inp("Net debt (borrowings incl. leases − cash)", "=Historicals!G14-770", CR, "nd", link=True, note="Cash & investments ₹770 cr at Mar-26 (stockanalysis.com).")
    inp("Shares outstanding (crore)", 65.23, '0.00', "sh", "Market cap ₹2,30,796 cr ÷ price ₹3,538.")
    inp("Share price (₹, 16 Dec 2026)", 3538, RS, "px")
    ws.cell(5 + len(A), 1, f"Fade stage length: {fade} years (growth falls in a straight line to terminal growth)").font = F(italic=True, color="666666")
    # explicit forecast
    r0 = 5 + len(A) + 2
    bar(ws, r0, f"Stage 1: explicit forecast, FY27–FY36")
    cols = [3 + i for i in range(N)]
    for i, c in enumerate(cols): put(ws, r0, c, f"FY{(YR0 + i) % 100:02d}").font = F(bold=True, color="FFFFFF")
    R = {}
    names = ["Stores added", "Stores at year end", "Average stores", "Revenue per average store", "Revenue", "Revenue growth", "EBITDA margin", "EBITDA",
             "D&A", "EBIT", "Tax on EBIT", "NOPAT", "Capex: new stores", "Capex: maintenance", "Increase in working capital", "Free cash flow to firm (FCFF)",
             "Discount period (years)", "Discount factor", "PV of FCFF"]
    for k, nm in enumerate(names): R[nm] = r0 + 1 + k; ws.cell(R[nm], 1, nm).font = F(bold=nm in ("Revenue", "FCFF", "Free cash flow to firm (FCFF)"))
    for i, c in enumerate(cols):
        cl, pl = L(c), L(c - 1)
        first = i == 0
        put(ws, R["Stores added"], c, a["add"][i], CR, inp=True)
        put(ws, R["Stores at year end"], c, f"={A['s26'] if first else pl + str(R['Stores at year end'])}+{cl}{R['Stores added']}", CR)
        put(ws, R["Average stores"], c, f"=({A['s26'] if first else pl + str(R['Stores at year end'])}+{cl}{R['Stores at year end']})/2", CR1)
        put(ws, R["Revenue per average store"], c, f"={A['rps26']}*(1+{A['g27']})" if first else f"={pl}{R['Revenue per average store']}*(1+{A['g']})", CR1)
        put(ws, R["Revenue"], c, f"={cl}{R['Revenue per average store']}*{cl}{R['Average stores']}", CR, bold=True)
        put(ws, R["Revenue growth"], c, f"={cl}{R['Revenue']}/{A['rev26'] if first else pl + str(R['Revenue'])}-1", PCT)
        put(ws, R["EBITDA margin"], c, f"={A['m27']}" if first else f"={A['m']}", PCT)
        put(ws, R["EBITDA"], c, f"={cl}{R['Revenue']}*{cl}{R['EBITDA margin']}", CR)
        put(ws, R["D&A"], c, f"={cl}{R['Revenue']}*{A['da']}", CR)
        put(ws, R["EBIT"], c, f"={cl}{R['EBITDA']}-{cl}{R['D&A']}", CR)
        put(ws, R["Tax on EBIT"], c, f"={cl}{R['EBIT']}*{A['tax']}", CR)
        put(ws, R["NOPAT"], c, f"={cl}{R['EBIT']}-{cl}{R['Tax on EBIT']}", CR)
        put(ws, R["Capex: new stores"], c, f"={cl}{R['Stores added']}*{A['cps']}*(1+{A['cinf']})^{cl}{R['Discount period (years)']}", CR)
        put(ws, R["Capex: maintenance"], c, f"={cl}{R['Revenue']}*{A['maint']}", CR)
        put(ws, R["Increase in working capital"], c, f"=({cl}{R['Revenue']}-{A['rev26'] if first else pl + str(R['Revenue'])})*{A['nwc']}", CR)
        put(ws, R["Free cash flow to firm (FCFF)"], c, f"={cl}{R['NOPAT']}+{cl}{R['D&A']}-{cl}{R['Capex: new stores']}-{cl}{R['Capex: maintenance']}-{cl}{R['Increase in working capital']}", CR, bold=True)
        put(ws, R["Discount period (years)"], c, i + 1, '0')
        put(ws, R["Discount factor"], c, f"=1/(1+{A['wacc']})^{cl}{R['Discount period (years)']}", '0.000')
        put(ws, R["PV of FCFF"], c, f"={cl}{R['Free cash flow to firm (FCFF)']}*{cl}{R['Discount factor']}", CR)
    lastc = L(cols[-1])
    # stage 2
    s0 = R["PV of FCFF"] + 2
    bar(ws, s0, f"Stage 2: fade, FY37–FY{(YR0 + N + fade - 1) % 100:02d} (growth glides to terminal growth; reinvestment = growth ÷ return on capital)", 3 + fade - 1 if fade > 10 else 13)
    S = {nm: s0 + 1 + k for k, nm in enumerate(["Year", "Growth", "NOPAT", "Reinvestment rate", "FCFF", "Discount period (years)", "PV of FCFF"])}
    for nm, rr in S.items():
        if nm != "Year": ws.cell(rr, 1, nm).font = F()
    gl = f"${lastc}${R['Revenue growth']}"
    for j in range(1, fade + 1):
        c = 2 + j; cl, pl = L(c), L(c - 1)
        put(ws, S["Year"], c, f"FY{(YR0 + N + j - 1) % 100:02d}", bold=True)
        put(ws, S["Growth"], c, f"={gl}+({A['tg']}-{gl})*{j}/{fade}", PCT)
        put(ws, S["NOPAT"], c, f"={(f'${lastc}${R[chr(78)+chr(79)+chr(80)+chr(65)+chr(84)]}' if j == 1 else pl + str(S['NOPAT']))}*(1+{cl}{S['Growth']})", CR)
        put(ws, S["Reinvestment rate"], c, f"={cl}{S['Growth']}/{A['roic2']}", PCT)
        put(ws, S["FCFF"], c, f"={cl}{S['NOPAT']}*(1-{cl}{S['Reinvestment rate']})", CR)
        put(ws, S["Discount period (years)"], c, N + j, '0')
        put(ws, S["PV of FCFF"], c, f"={cl}{S['FCFF']}/(1+{A['wacc']})^{cl}{S['Discount period (years)']}", CR)
    s2last = L(2 + fade)
    # valuation
    v0 = S["PV of FCFF"] + 2
    bar(ws, v0, "Valuation")
    V = {}
    items = [
     ("PV of stage 1 FCFF", f"=SUM(C{R['PV of FCFF']}:{lastc}{R['PV of FCFF']})", CR),
     ("PV of stage 2 FCFF", f"=SUM(C{S['PV of FCFF']}:{s2last}{S['PV of FCFF']})", CR),
     ("Terminal FCFF (NOPAT × (1+g) × (1 − g ÷ return on capital))", f"={s2last}{S['NOPAT']}*(1+{A['tg']})*(1-{A['tg']}/{A['roict']})", CR),
     ("Terminal value at end of stage 2", "=B{tf}/({w}-{g})", CR),
     ("PV of terminal value", "=B{tv}/(1+{w})^" + str(N + fade), CR),
     ("Enterprise value", "=B{p1}+B{p2}+B{ptv}", CR),
     ("Less: net debt", f"={A['nd']}", CR),
     ("Equity value", "=B{ev}-B{nd}", CR),
     ("Value per share (₹)", "=B{eq}/" + A["sh"], RS),
     ("Upside / (downside) vs share price", "=B{vps}/" + A["px"] + "-1", PCT),
     ("Terminal value as % of enterprise value", "=B{ptv}/B{ev}", PCT),
     ("Revenue CAGR FY26–FY36", f"=({lastc}{R['Revenue']}/{A['rev26']})^(1/10)-1", PCT),
     ("Implied EV / FY27 EBITDA", "=B{ev}/C" + str(R["EBITDA"]), MULT),
    ]
    keys = ["p1", "p2", "tf", "tv", "ptv", "ev", "nd", "eq", "vps", "up", "tvs", "cagr", "mult"]
    for k, (lab, f, fmt) in zip(keys, items): V[k] = v0 + 1 + len(V)
    for k, (lab, f, fmt) in zip(keys, items):
        f = f.format(w=A["wacc"], g=A["tg"], **{kk: vv for kk, vv in V.items()})
        ws.cell(V[k], 1, lab).font = F(bold=k in ("ev", "vps"))
        put(ws, V[k], 2, f, fmt, bold=k in ("ev", "vps"))
    ws.cell(V["vps"], 2).fill = YEL
    ws.column_dimensions["A"].width = 52; ws.column_dimensions["B"].width = 12
    for c in range(3, 3 + max(N, fade)): ws.column_dimensions[L(c)].width = 9.5
    ws.freeze_panes = "B4"
    out[name] = dict(ws=ws, A=A, R=R, S=S, V=V, lastc=lastc, s2last=s2last, fade=fade)
for nm, a in SCEN.items(): dcf_sheet(nm, a)

# sensitivity on the base sheet: value per share for WACC x terminal growth
b = out["Base"]; ws = b["ws"]; A = b["A"]; R = b["R"]; V = b["V"]
r0 = V["mult"] + 3
bar(ws, r0, "Sensitivity: value per share (₹) for WACC (rows) × terminal growth (columns), Base operating case")
gs = [0.05, 0.055, 0.06, 0.065, 0.07]; ws_ = [0.10, 0.105, 0.11, 0.1175, 0.125]
# helper: fade-stage NOPAT and FCFF for each terminal growth
h0 = r0 + 9
ws.cell(h0 - 1, 1, "Helper rows for the grid: fade-stage growth, NOPAT and FCFF for each terminal growth").font = F(italic=True, color="666666")
gl = f"${b['lastc']}${R['Revenue growth']}"; nop10 = f"${b['lastc']}${R['NOPAT']}"
helper = {}
for k, g in enumerate(gs):
    rg, rn, rf_ = h0 + 3 * k, h0 + 3 * k + 1, h0 + 3 * k + 2
    ws.cell(rg, 1, f"g = {g:.1%}: growth").font = F(color="666666"); ws.cell(rn, 1, "  NOPAT").font = F(color="666666"); ws.cell(rf_, 1, "  FCFF").font = F(color="666666")
    put(ws, rg, 2, g, PCT, inp=True)
    for j in range(1, 11):
        c = 2 + j; cl, pl = L(c), L(c - 1)
        put(ws, rg, c, f"={gl}+($B${rg}-{gl})*{j}/10", PCT)
        put(ws, rn, c, f"={nop10 if j == 1 else pl + str(rn)}*(1+{cl}{rg})", CR)
        put(ws, rf_, c, f"={cl}{rn}*(1-{cl}{rg}/{A['roic2']})", CR)
    helper[g] = (rg, rn, rf_)
per = h0 + 3 * len(gs)
ws.cell(per, 1, "  Discount periods (stage 2)").font = F(color="666666")
for j in range(1, 11): put(ws, per, 2 + j, 10 + j, '0')
ws.cell(r0 + 1, 1, "WACC ↓  /  terminal growth →").font = F(bold=True)
for k, g in enumerate(gs): put(ws, r0 + 1, 3 + k, f"=$B${helper[g][0]}", PCT, bold=True)
for i, w in enumerate(ws_):
    rr = r0 + 2 + i
    put(ws, rr, 2, w, PCT, inp=True, bold=True)
    for k, g in enumerate(gs):
        rg, rn, rf_ = helper[g]; c = L(3 + k)
        explicit = f"NPV($B{rr},$C${R['Free cash flow to firm (FCFF)']}:${b['lastc']}${R['Free cash flow to firm (FCFF)']})"
        stage2 = f"SUMPRODUCT($C${rf_}:$L${rf_}/(1+$B{rr})^$C${per}:$L${per})"
        tv = f"$L${rn}*(1+{c}${r0+1})*(1-{c}${r0+1}/{A['roict']})/($B{rr}-{c}${r0+1})/(1+$B{rr})^20"
        put(ws, rr, 3 + k, f"=({explicit}+{stage2}+{tv}-{A['nd']})/{A['sh']}", RS)
ws.cell(r0 + 8, 1, "The base sheet's own WACC is 11.75%; the grid recomputes the whole DCF at each WACC and terminal growth.").font = F(italic=True, color="666666")

# ---------------- Comps ----------------
C = wb.create_sheet("Comps", 1)
title(C, "Listed Indian retail peers – trading multiples (₹ crore)", "Prices and balance sheets from screener.in (16–17 Dec 2026); V-Mart price 16 Dec 2026. EBITDA is after Ind AS 116, so lease liabilities count as debt.")
hdr = ["Company", "Format", "Share price (₹)", "Market cap", "Borrowings incl. leases", "Cash & investments", "Enterprise value", "Revenue (TTM)", "EBITDA (TTM)", "Net profit (TTM)", "EBITDA margin", "EV / revenue", "EV / EBITDA", "P / E"]
bar(C, 4, "", len(hdr))
for i, h in enumerate(hdr): c = C.cell(4, 1 + i, h); c.font = F(bold=True, color="FFFFFF"); c.alignment = Alignment(wrap_text=True, vertical="center")
C.row_dimensions[4].height = 30
peers = [("Trent", "Fashion (Westside, Zudio)", 3227, 172087, 2561, 1385, 22001, 4169, 1909, "Cash proxy = investments on screener."),
         ("Vishal Mega Mart", "Value hypermarket", 84.3, 39494, 1988, 1119, 13910, 1987, 897, "Cash proxy = investments on screener."),
         ("V-Mart Retail", "Value fashion, tier-2/3", 790, 6291, 958, 18, 3789, 514, 124, "FY26 figures (no TTM column on screener)."),
         ("Avenue Supermarts (DMart)", "Value grocery & general merchandise", 3538, 230796, 2425, 770, 74223, 5566, 3116, "Cash & investments at Mar-26 from stockanalysis.com.")]
for i, p in enumerate(peers):
    r = 5 + i
    C.cell(r, 1, p[0]).font = F(bold=i == 3); C.cell(r, 2, p[1]).font = F()
    for j, v in enumerate(p[2:6]): put(C, r, 3 + j, v, RS if j == 0 else CR, inp=True)
    for j, v in enumerate(p[6:9]): put(C, r, 8 + j, v, CR, inp=True)
    C.cell(r, 3).comment = Comment(p[9], "Souvik")
    put(C, r, 7, f"=D{r}+E{r}-F{r}", CR)
    put(C, r, 11, f"=I{r}/H{r}", PCT); put(C, r, 12, f"=G{r}/H{r}", MULT); put(C, r, 13, f"=G{r}/I{r}", MULT); put(C, r, 14, f"=D{r}/J{r}", MULT)
C.cell(9, 1, "Peer median (excl. DMart)").font = F(bold=True); C.cell(10, 1, "Peer mean (excl. DMart)").font = F(bold=True)
for col in (11, 12, 13, 14):
    cl = L(col); fmt = PCT if col == 11 else MULT
    put(C, 9, col, f"=MEDIAN({cl}5:{cl}7)", fmt, bold=True); put(C, 10, col, f"=AVERAGE({cl}5:{cl}7)", fmt)
C.cell(12, 1, "What peer multiples imply for DMart").font = F(bold=True, size=10)
imp = [("At peer median EV/EBITDA", "=(M9*I8-(E8-F8))/65.23"), ("At peer mean EV/EBITDA", "=(M10*I8-(E8-F8))/65.23"),
       ("At Trent's EV/EBITDA (best-in-class peer)", "=(M5*I8-(E8-F8))/65.23"), ("At peer median P/E", "=N9*J8/65.23")]
for i, (lab, f) in enumerate(imp):
    C.cell(13 + i, 1, lab).font = F(); put(C, 13 + i, 3, f, RS); put(C, 13 + i, 4, f"=C{13+i}/C8-1", PCT)
C.cell(12, 3, "₹ per share").font = F(bold=True); C.cell(12, 4, "vs price").font = F(bold=True)
C.cell(18, 1, "Read-across: DMart trades at ~42x EBITDA and ~74x earnings, a premium to every peer except Trent, despite the thinnest margin (7.5%). The market pays for its record: no losses, almost no debt and ~20% growth for a decade.").font = F(italic=True)
C.column_dimensions["A"].width = 30; C.column_dimensions["B"].width = 26
for c in range(3, 15): C.column_dimensions[L(c)].width = 11

# ---------------- Summary ----------------
Sm = wb.create_sheet("Summary", 0)
title(Sm, "Avenue Supermarts (DMart): what is the share price pricing in?", "Independent valuation exercise by Souvik Mondal, BITS Pilani · Dec 2026 · not investment advice")
bar(Sm, 4, "Valuation summary (₹ per share)", 6)
for i, h in enumerate(["Method", "Value per share", "vs ₹3,538 price", "Key assumptions"]): Sm.cell(5, 1 + i, h).font = F(bold=True)
rows_s = [("DCF – Bear case", "Bear"), ("DCF – Base case", "Base"), ("DCF – Bull case", "Bull"), ("DCF – Market-implied case", "Market-implied")]
for i, (lab, nm) in enumerate(rows_s):
    r = 6 + i; v = out[nm]["V"]
    Sm.cell(r, 1, lab).font = F()
    put(Sm, r, 2, f"='DCF {nm}'!B{v['vps']}", RS, link=True); put(Sm, r, 3, f"='DCF {nm}'!B{v['up']}", PCT, link=True)
    Sm.cell(r, 4, SCEN[nm]["why"]).font = F(); Sm.cell(r, 4).alignment = Alignment(wrap_text=True, vertical="top")
    Sm.row_dimensions[r].height = 36
for i, (lab, rr) in enumerate([("Comps – peer median EV/EBITDA", 13), ("Comps – Trent's EV/EBITDA", 15), ("Comps – peer median P/E", 16)]):
    r = 10 + i; Sm.cell(r, 1, lab).font = F(); put(Sm, r, 2, f"=Comps!C{rr}", RS, link=True); put(Sm, r, 3, f"=Comps!D{rr}", PCT, link=True)
Sm.cell(14, 1, "Share price, 16 Dec 2026").font = F(bold=True); put(Sm, 14, 2, 3538, RS, inp=True)
Sm.cell(16, 1, "How to read this model").font = F(bold=True, size=10)
for i, t in enumerate([
  "1. Revenue is built from stores: stores added each year × revenue per average store (FY26: ₹150 cr per store).",
  "2. Free cash flow = NOPAT + D&A − capex for new stores (~₹45 cr each) − maintenance capex − extra working capital.",
  "3. Three stages: 10 explicit years, 10 years where growth fades to terminal growth (reinvestment = growth ÷ return on capital), then a terminal value.",
  "4. Change any blue cell on a DCF sheet; the base sheet also has a WACC × terminal-growth grid.",
  "Sources: screener.in (financials, prices), company results for Q4 FY26 and Q2 FY27 (stores, margins), stockanalysis.com (cash)."]):
    Sm.cell(17 + i, 1, t).font = F()
Sm.column_dimensions["A"].width = 34; Sm.column_dimensions["B"].width = 15; Sm.column_dimensions["C"].width = 15; Sm.column_dimensions["D"].width = 95
for wsx in wb.worksheets:
    wsx.sheet_view.showGridLines = False
wb.save("DMart_Valuation_Model.xlsx"); print("saved DMart_Valuation_Model.xlsx")
