"""Build fred_cpiaucsl_1947_2026.xlsx from the FRED CSV download
https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL (accessed 2026-12-14)."""
import sys, pandas as pd
src, out = sys.argv[1:3]
d = pd.read_csv(src, parse_dates=["observation_date"])
d = d.rename(columns={"observation_date": "Month", "CPIAUCSL": "CPI"})
d["Month"] = d["Month"].dt.strftime("%Y-%m")
about = pd.DataFrame({"Field": ["Missing values", "Series", "Source", "Units", "Frequency", "Rows", "Download URL", "Series page", "Accessed", "Terms", "Citation"],
 "Description": [
  "2025-10 is blank in the FRED download (no value published); left blank here",
  "CPIAUCSL: Consumer Price Index for All Urban Consumers: All Items in U.S. City Average",
  "U.S. Bureau of Labor Statistics, retrieved from FRED, Federal Reserve Bank of St. Louis",
  "Index 1982-1984 = 100, seasonally adjusted",
  "Monthly",
  f"{len(d)} months, {d.Month.iloc[0]} to {d.Month.iloc[-1]}",
  "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL",
  "https://fred.stlouisfed.org/series/CPIAUCSL",
  "2026-12-14",
  "Public domain (FRED copyright note: https://fred.stlouisfed.org/legal/#copyright-public-domain); citation requested",
  "U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers: All Items in U.S. City Average [CPIAUCSL], retrieved from FRED, Federal Reserve Bank of St. Louis; https://fred.stlouisfed.org/series/CPIAUCSL, December 14, 2026."]})
with pd.ExcelWriter(out) as w:
    d.to_excel(w, sheet_name="cpi_monthly", index=False)
    about.to_excel(w, sheet_name="about", index=False)
print(d.shape, d.isna().sum().to_dict(), d.head(2).values.tolist(), d.tail(2).values.tolist())
