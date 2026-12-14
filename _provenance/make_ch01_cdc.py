"""Build cdc_wonder_infant_mortality_2007_2024.xlsx from parsed WONDER CSVs."""
import sys, pandas as pd
srace, brace, out = sys.argv[1:4]
num = lambda s: pd.to_numeric(s.astype(str).str.replace(",", ""), errors="coerce")
def load(p, col):
    d = pd.read_csv(p, header=None, names=["Year", col, "Deaths", "Births", "RatePer1000"])
    for c in ["Deaths", "Births", "RatePer1000"]:
        d[c] = num(d[c])
    return d
s = load(srace, "MotherSingleRace")
b = load(brace, "MotherBridgedRaceHispanicOrigin")
about = pd.DataFrame({"Field": ["Source", "Database", "Query", "Rows shown", "Deaths",
                                "Births", "RatePer1000", "Accessed", "Citation", "Terms"],
  "Description": [
    "CDC WONDER, Linked Birth / Infant Death Records, National Center for Health Statistics",
    "Linked Birth / Infant Death Records, 2007-2024 (database D69), https://wonder.cdc.gov/lbd-current.html",
    "National totals (the WONDER API returns national data only), grouped by Year of Death and by mother's race variable",
    "Rows with zero deaths are hidden by WONDER; 'Not Available' marks years in which a race variable was not collected",
    "Infant deaths (under 1 year), weighted counts",
    "Live births",
    "Infant deaths per 1,000 live births",
    "2026-12-14",
    "Centers for Disease Control and Prevention, National Center for Health Statistics. Linked Birth / Infant Death Records 2007-2024 on CDC WONDER Online Database. Accessed 2026-12-14.",
    "Use is subject to the CDC WONDER data use restrictions, https://wonder.cdc.gov/datause.html"]})
with pd.ExcelWriter(out) as w:
    s.to_excel(w, sheet_name="single_race", index=False)
    b.to_excel(w, sheet_name="bridged_race_hispanic", index=False)
    about.to_excel(w, sheet_name="about", index=False)
print(s.shape, b.shape)
