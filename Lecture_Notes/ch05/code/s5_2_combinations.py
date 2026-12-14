"""Section 5.2 Combinations of continuous functions: cooling degree days as a composition
max(T - 18.33, 0), built from a fitted seasonal model and from the data.
Run from ch05:  python code/s5_2_combinations.py"""
import math
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
d["Tmean"] = (d.TMAX_C + d.TMIN_C) / 2
t = np.arange(1, len(d) + 1, dtype=float)
w = 2 * math.pi / 365.25
X = np.column_stack([np.ones_like(t), np.cos(w * t), np.sin(w * t)])
coef, *_ = np.linalg.lstsq(X, d.Tmean.to_numpy(), rcond=None)
a, b, c = (float(v) for v in coef)
M = lambda s: a + b * math.cos(w * s) + c * math.sin(w * s)       # continuous: sums/products of continuous
base = (65 - 32) * 5 / 9                                            # 65 F in C = 18.333...
cdd = lambda T: max(T - base, 0.0)                                  # continuous: max(g, 0) = (g + |g|)/2
hdd = lambda T: max(base - T, 0.0)
print(f"model for daily mean temperature: {a:.3f} {b:+.3f} cos(wx) {c:+.3f} sin(wx); base 65 F = {base:.4f} C")

# The composition cdd(M(x)) is continuous; compare its yearly integral with degree days from the data
grid = np.linspace(0, 365.25, 365 * 24 + 1)
vals = np.array([cdd(M(s)) for s in grid])
model_cdd = float(np.sum((vals[1:] + vals[:-1]) / 2 * np.diff(grid)))
vals_h = np.array([hdd(M(s)) for s in grid])
model_hdd = float(np.sum((vals_h[1:] + vals_h[:-1]) / 2 * np.diff(grid)))
d["year"] = d.Date.dt.year
data = d.groupby("year").Tmean.agg(lambda s: pd.Series([cdd(v) for v in s]).sum()).round(1)
data_h = d.groupby("year").Tmean.agg(lambda s: pd.Series([hdd(v) for v in s]).sum()).round(1)
print(f"model: cooling degree days per year (C-days) = {model_cdd:.1f}, heating = {model_hdd:.1f}")
print("data, cooling degree days by year:", data.to_dict())
print("data, heating degree days by year:", data_h.to_dict())
print(f"data means 2015-2024: cooling {data.mean():.1f}, heating {data_h.mean():.1f}")

# The kink: cdd(T) is continuous at T = base but its slope jumps from 0 to 1
for h in [0.1, 0.01, 0.001]:
    print(f"h = {h}: cdd(base - h) = {cdd(base - h):.4f}, cdd(base) = {cdd(base):.4f}, cdd(base + h) = {cdd(base + h):.4f}")
