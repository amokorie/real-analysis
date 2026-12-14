"""Section 2.4 Applications of the supremum property: sup of sums, the Archimedean
property, sqrt(2) as a supremum, and density.  Run from ch02:  python code/s2_4_sup_applications.py"""
import math
from fractions import Fraction
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
d["Year"] = d["Date"].dt.year

# 1. sup(f + g) <= sup f + sup g, with f = TMAX and g = -TMIN on the days of each year
rows = []
for y, g in d.groupby("Year"):
    lhs = (g.TMAX_C - g.TMIN_C).max()                  # sup of daily range
    rhs = g.TMAX_C.max() + (-g.TMIN_C).max()           # sup TMAX - inf TMIN
    rows.append((y, round(lhs, 1), round(rhs, 1)))
print("year, sup(TMAX - TMIN), sup TMAX - inf TMIN")
for r in rows:
    print(*r)
print("inequality holds every year:", all(l <= r for _, l, r in rows))

# 2. Archimedean property: for t > 0 find the least n with 1/n < t
for t in [0.5, 0.01, 0.0003]:
    n = math.floor(1 / t) + 1
    print(f"t = {t}: least n with 1/n < t is {n} (1/n = {1/n:.6g}); n-1 fails: {1/(n-1) >= t}")

# 3. sqrt(2) = sup{x >= 0 : x^2 < 2}, approximated by bisection on [1, 2]
lo, hi = Fraction(1), Fraction(2)
for _ in range(30):
    mid = (lo + hi) / 2
    if mid * mid < 2:
        lo = mid
    else:
        hi = mid
print("after 30 halvings:", float(lo), "<= sqrt 2 <=", float(hi), "| width =", float(hi - lo))
print("lo^2 < 2 < hi^2:", lo * lo < 2 < hi * hi, "| math.sqrt(2) =", math.sqrt(2))

# 4. Density: a rational strictly between two readings that differ by 0.1 C
x, y = Fraction(378, 10), Fraction(379, 10)
n = math.floor(1 / (y - x)) + 1                        # n(y - x) > 1
m = math.floor(n * x) + 1                              # nx < m < ny
print(f"n = {n}, m = {m}: {x} < {Fraction(m, n)} < {y} :", x < Fraction(m, n) < y)
