"""Section 5.3 Continuous functions on intervals: maximum-minimum and bisection (location of roots)
on a fitted seasonal model and on a piecewise-linear interpolation of the data.
Run from ch05:  python code/s5_3_intervals.py"""
import math
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
t = np.arange(1, len(d) + 1, dtype=float)
w = 2 * math.pi / 365.25
X = np.column_stack([np.ones_like(t), np.cos(w * t), np.sin(w * t)])
coef, *_ = np.linalg.lstsq(X, d.TMAX_C.to_numpy(), rcond=None)
a, b, c = (float(v) for v in coef)
M = lambda s: a + b * math.cos(w * s) + c * math.sin(w * s)
A, phi = math.hypot(b, c), math.atan2(c, b)
print(f"M(x) = {a:.3f} + {A:.3f} cos(w x {-phi:+.4f}); on [0, 365.25]: max {a + A:.3f} at x = {(phi / w) % 365.25:.2f}, min {a - A:.3f} at x = {((phi + math.pi) / w) % 365.25:.2f}")
grid = np.linspace(0, 365.25, 100001)
vals = np.array([M(s) for s in grid])
print(f"grid check: max {vals.max():.3f} at x = {grid[vals.argmax()]:.2f}, min {vals.min():.3f} at x = {grid[vals.argmin()]:.2f}")

# Bisection: f(x) = M(x) - 30 changes sign on [60, 200]
def bisect(f, lo, hi, n):
    assert f(lo) * f(hi) < 0
    for _ in range(n):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return lo, hi
f = lambda s: M(s) - 30
print(f"f(60) = {f(60):.3f}, f(200) = {f(200):.3f}")
for n in [5, 10, 20, 30]:
    lo, hi = bisect(f, 60, 200, n)
    print(f"after {n} halvings: root in [{lo:.8f}, {hi:.8f}], width {hi - lo:.2e}")
lo, _ = bisect(f, 200, 340, 40)
print(f"the model falls back through 30 C at x = {lo:.3f} (by bisection on [200, 340])")

# Piecewise-linear interpolation of the data is continuous on [1, 365]: first crossing of 32.2 C (90 F) each year
d["year"] = d.Date.dt.year
for yr in [2015, 2019, 2024]:
    yy = d[d.year == yr].TMAX_C.to_numpy()
    k = int(np.argmax(yy >= 32.2))
    frac = (32.2 - yy[k - 1]) / (yy[k] - yy[k - 1])
    print(f"{yr}: day {k} has {yy[k - 1]}, day {k + 1} has {yy[k]}; the interpolated curve first reaches 32.2 at day {k + frac:.2f}")
