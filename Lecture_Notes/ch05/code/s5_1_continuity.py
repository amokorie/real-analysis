"""Section 5.1 Continuous functions: delta(eps) for a piecewise-linear temperature curve,
discontinuities of the monthly CPI step function, and Thomae's function.
Run from ch05:  python code/s5_1_continuity.py"""
from fractions import Fraction as F
import math
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
y = d.TMAX_C.to_numpy()[:365]                     # 2015, days 1..365
x = np.arange(1, 366)
# Piecewise-linear interpolation L(t) is continuous. Near a node c, |L(t) - L(c)| <= s |t - c| with s the
# larger adjacent slope, so delta = eps / s works (for delta <= 1).
slopes = np.abs(np.diff(y))                       # slope on [k, k+1] in C per day
eps = 1.0
local = np.maximum(np.r_[slopes[0], slopes], np.r_[slopes, slopes[-1]])
delta = np.minimum(1.0, eps / np.maximum(local, 1e-12))
print(f"2015, eps = {eps} C: delta at nodes ranges from {delta.min():.4f} to {delta.max():.4f} days")
k = int(delta.argmin())
print(f"smallest delta at day {x[k]} ({d.Date[k].date()}): neighbouring slopes {slopes[max(k-1,0)]:.1f} and {slopes[min(k, len(slopes)-1)]:.1f} C/day")
print("days with delta = 1 (no change of more than eps on either side):", int((delta == 1).sum()))

# The CPI step function is discontinuous exactly at month starts where the value changes
c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna().reset_index(drop=True)
jumps = (c.CPI.diff().fillna(0) != 0).sum()
print(f"CPI step function: {len(c) - 1} month boundaries after the first, {jumps} with a jump (discontinuity), {len(c) - 1 - jumps} without")

# Thomae's function: h(p/q) = 1/q, h(irrational) = 0. Near c = sqrt(2)/2, rationals with small q are far away
c0 = math.sqrt(2) / 2
for q_max in [10, 100, 1000]:
    best = min(abs(F(p, q) - F(c0)) for q in range(1, q_max + 1) for p in [math.floor(c0 * q), math.ceil(c0 * q)])
    print(f"closest rational to sqrt(2)/2 with denominator <= {q_max}: distance {float(best):.2e} (so h < 1/{q_max} within this distance)")
