"""Section 5.4 Uniform continuity: delta(eps, c) for 1/x and x^2, Lipschitz constants of
piecewise-linear curves through NOAA and CPI data, and the effect of a shock.
Run from ch05:  python code/s5_4_uniform.py"""
import numpy as np
import pandas as pd

# 1. f(x) = 1/x on (0, 1]: the best delta at c for eps is eps c^2 / (1 + eps c)  -> 0 as c -> 0
eps = 0.1
for c in [1, 0.1, 0.01, 0.001]:
    print(f"1/x, eps = {eps}, c = {c}: largest delta = {eps * c * c / (1 + eps * c):.3e}")
# 2. g(x) = x^2: on [0, b], delta = eps / (2b) works for every c; on R no single delta works
for b in [1, 10, 100]:
    print(f"x^2 on [0, {b}]: Lipschitz constant 2b = {2 * b}, uniform delta for eps = 0.1: {0.1 / (2 * b):.1e}")
for c in [10, 1000, 1e5]:
    print(f"x^2 at c = {c:g}: |(c + 0.001)^2 - c^2| = {(c + 0.001) ** 2 - c ** 2:.4f}")

# 3. Piecewise-linear interpolations are Lipschitz: constant = largest |slope|
d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
s = np.abs(np.diff(d.TMAX_C.to_numpy()))
k = int(s.argmax())
print(f"TMAX interpolation 2015-2024: Lipschitz constant K = {s.max():.1f} C/day, from {d.Date[k].date()} ({d.TMAX_C[k]}) to {d.Date[k + 1].date()} ({d.TMAX_C[k + 1]})")
print(f"uniform delta for eps = 1 C: {1 / s.max():.4f} days; 99th percentile of |slope|: {np.quantile(s, 0.99):.1f} C/day")

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna().reset_index(drop=True)
r = c.CPI.diff().abs().to_numpy()[1:]
for start, end in [("1947-01", "2007-12"), ("1947-01", "2026-11")]:
    m = (c.Month[1:] >= start) & (c.Month[1:] <= end)
    rr = r[m.to_numpy()]
    i = int(np.argmax(np.where(m.to_numpy(), r, -1)))
    print(f"CPI interpolation {start} to {end}: Lipschitz constant {rr.max():.3f} index points/month (at {c.Month[i + 1]}); uniform delta for eps = 0.5: {0.5 / rr.max():.3f} months")
