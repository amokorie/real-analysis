"""Section 5.6 Monotone and inverse functions: cumulative rainfall as an increasing function,
its jumps, and its inverse ("by which day had half the year's rain fallen?").
Run from ch05:  python code/s5_6_monotone_inverse.py"""
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
d["year"] = d.Date.dt.year
rows = []
for yr, g in d.groupby("year"):
    p = g.PRCP_mm.to_numpy()
    cum = np.cumsum(p)                       # step function R(t): rain up to the end of day t; increasing
    total = float(cum[-1])
    wet = int((p > 0).sum())                 # jumps of the step function = days with rain
    # Piecewise-linear version through (0, 0), (1, cum_1), ... is continuous and increasing; it is strictly
    # increasing except on dry days. Its generalized inverse at q: least t with R(t) >= q
    q = total / 2
    k = int(np.argmax(cum >= q))             # 0-based day index where half is first reached
    prev = cum[k - 1] if k > 0 else 0.0
    t_half = k + (q - prev) / (cum[k] - prev)
    rows.append((yr, round(total, 1), wet, len(p) - wet, round(float(t_half), 2), str(g.Date.iloc[k].date())))
print("year, total mm, days with a jump (rain), flat days, interpolated day half the total was reached, date")
for r in rows:
    print(r)
largest = d.loc[d.PRCP_mm.idxmax()]
print(f"largest single jump: {largest.PRCP_mm} mm on {largest.Date.date()}")

# Strictly increasing continuous functions have continuous inverses: x -> x^3 + x on [0, 2]
f = lambda x: x**3 + x
def finv(y, lo=0.0, hi=2.0):
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < y else (lo, m)
    return (lo + hi) / 2
for yv in [1, 2, 5, 10]:
    x = finv(yv)
    print(f"f^-1({yv}) = {x:.10f}, check f(x) = {f(x):.10f}")
