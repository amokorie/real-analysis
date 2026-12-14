"""Section 4.2 Limit theorems for functions: a continuous seasonal model fitted to daily NOAA data,
the sequential criterion, and squeeze examples.  Run from ch04:  python code/s4_2_limit_theorems.py"""
import math
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
t = np.arange(1, len(d) + 1, dtype=float)                 # day number, 1 = 2015-01-01
w = 2 * math.pi / 365.25
X = np.column_stack([np.ones_like(t), np.cos(w * t), np.sin(w * t)])
coef, *_ = np.linalg.lstsq(X, d.TMAX_C.to_numpy(), rcond=None)
a, b, c2 = (float(v) for v in coef)
amp, peak_day = math.hypot(b, c2), (math.atan2(c2, b) / w) % 365.25
print(f"model M(x) = {a:.3f} {b:+.3f} cos(wx) {c2:+.3f} sin(wx), w = 2 pi / 365.25")
print(f"mean {a:.2f} C, amplitude {amp:.2f} C, peak at day {peak_day:.1f} of the cycle (day 1 = Jan 1)")
M = lambda x: a + b * math.cos(w * x) + c2 * math.sin(w * x)
resid = d.TMAX_C.to_numpy() - X @ coef
print(f"residual standard deviation {resid.std():.2f} C, largest |residual| {np.abs(resid).max():.1f} C")

# Sequential criterion at c = 200.5 (between two days): x_n = c + 1/n -> c gives M(x_n) -> M(c)
cpt = 200.5
for n in [1, 10, 1000, 10**6]:
    print(f"n = {n}: M(c + 1/n) = {M(cpt + 1 / n):.6f}, |M(c + 1/n) - M(c)| = {abs(M(cpt + 1 / n) - M(cpt)):.2e}")

# Squeeze: sin(x)/x -> 1 and x sin(1/x) -> 0 as x -> 0
for x in [0.1, 0.01, 0.001]:
    print(f"x = {x}: cos x = {math.cos(x):.8f} <= sin(x)/x = {math.sin(x) / x:.8f} <= 1 ; |x sin(1/x)| = {abs(x * math.sin(1 / x)):.2e} <= |x|")

# No limit: sgn(x) along x_n = 1/n and y_n = -1/n; sin(1/x) along two sequences
print("sgn(1/n) -> 1, sgn(-1/n) -> -1")
xs = [1 / (math.pi / 2 + 2 * math.pi * k) for k in (1, 10, 1000)]
ys = [1 / (math.pi * k) for k in (1, 10, 1000)]
print("sin(1/x_n) for x_n = 1/(pi/2 + 2 pi n):", [round(math.sin(1 / x), 6) for x in xs], "| sin(1/y_n) for y_n = 1/(n pi):", [round(math.sin(1 / y), 6) + 0.0 for y in ys])
