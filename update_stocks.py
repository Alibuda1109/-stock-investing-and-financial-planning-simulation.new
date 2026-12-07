import json
import yfinance as yf

with open("stocks_db.json", "r", encoding="utf-8") as f:
    db = json.load(f)

for asset in db["assets"]:
    code = asset["code"]
    if code.startswith("FUND"):
        continue
    hist = yf.Ticker(f"{code}.TW").history(period="3y", interval="1mo")
    closes = [round(float(p), 2) for p in hist["Close"].dropna().tolist()[-36:]]
    if len(closes) == 36:
        asset["prices"] = closes

sample_hist = yf.Ticker("0050.TW").history(period="3y", interval="1mo")
months = [d.strftime("%Y-%m") for d in sample_hist.index[-36:]]
if len(months) == 36:
    db["months"] = months
    db["version"] = f"{months[-1]}-Auto"

with open("stocks_db.json", "w", encoding="utf-8") as f:
    json.dump(db, f, ensure_ascii=False, indent=2)
