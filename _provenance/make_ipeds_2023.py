"""Build the Section 1.1 dataset from the IPEDS 2023-24 Directory file (HD2023)."""
import sys
import pandas as pd

src, out = sys.argv[1], sys.argv[2]
d = pd.read_csv(src, encoding="latin-1")
d.columns = [c.replace("﻿", "").replace("ï»¿", "") for c in d.columns]
d = d[d["CYACTIVE"] == 1]  # currently active institutions only
control = {1: "Public", 2: "Private not-for-profit", 3: "Private for-profit"}
level = {1: "Four or more years", 2: "At least 2 but less than 4 years",
         3: "Less than 2 years"}
size = {1: "Under 1,000", 2: "1,000 - 4,999", 3: "5,000 - 9,999",
        4: "10,000 - 19,999", 5: "20,000 and above"}
out_df = pd.DataFrame({
    "UNITID": d["UNITID"],
    "Institution": d["INSTNM"],
    "City": d["CITY"],
    "State": d["STABBR"],
    "Control": d["CONTROL"].map(control),
    "Level": d["ICLEVEL"].map(level),
    "HBCU": d["HBCU"].map({1: "Yes", 2: "No"}),
    "LandGrant": d["LANDGRNT"].map({1: "Yes", 2: "No"}),
    "SizeCategory": d["INSTSIZE"].map(size).fillna("Not reported/applicable"),
})
out_df.to_excel(out, index=False, sheet_name="institutions")
print(out_df.shape)
print(out_df.isna().sum().to_dict())
