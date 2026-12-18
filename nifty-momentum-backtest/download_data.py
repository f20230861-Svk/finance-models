"""Download NSE daily prices for the current Nifty 50 stocks (and the index) from eod2_data."""
import os
import urllib.parse
import urllib.request

NIFTY50 = """ADANIENT ADANIPORTS APOLLOHOSP ASIANPAINT AXISBANK BAJAJ-AUTO BAJFINANCE BAJAJFINSV BEL
BHARTIARTL BSE CIPLA COALINDIA DRREDDY EICHERMOT ETERNAL GRASIM HCLTECH HDFCBANK HDFCLIFE HINDALCO
HINDUNILVR ICICIBANK INDIGO INFY ITC JIOFIN JSWSTEEL KOTAKBANK LT M&M MARUTI MAXHEALTH NESTLEIND NTPC
ONGC POWERGRID RELIANCE SBILIFE SBIN SHRIRAMFIN SUNPHARMA TATACONSUM TMPV TATASTEEL TCS TECHM TITAN
TRENT ULTRACEMCO""".split()   # Nifty 50 as of Dec 2026 (BSE replaced Wipro on 30 Sep 2026)

BASE = "https://raw.githubusercontent.com/BennyThadikaran/eod2_data/main/daily/"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA, exist_ok=True)

for sym in NIFTY50:
    name = sym.lower()
    urllib.request.urlretrieve(BASE + urllib.parse.quote(name) + ".csv", os.path.join(DATA, name + ".csv"))
    print("ok", sym)
urllib.request.urlretrieve(BASE + "nifty%2050.csv", os.path.join(DATA, "nifty50_index.csv"))
print("ok NIFTY 50 index")
