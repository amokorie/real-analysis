"""Section 4.1 Limits of functions: cluster points, delta(eps) tables, and the step artifact
of storing temperatures to 0.1 C.  Run from ch04:  python code/s4_1_limits_of_functions.py"""
import math
import pandas as pd

# 1. delta(eps) for f(x) = x^2 at c = 3: |x^2 - 9| = |x - 3||x + 3| <= 7|x - 3| when |x - 3| < 1
for eps in [1, 0.1, 0.001]:
    delta = min(1, eps / 7)
    # check on a fine grid inside (3 - delta, 3 + delta)
    worst = max(abs((3 + t * delta) ** 2 - 9) for t in [k / 10000 for k in range(-9999, 10000)])
    print(f"eps = {eps}: delta = {delta:.6f}, largest |x^2 - 9| found on the grid = {worst:.6f} < eps: {worst < eps}")

# 2. Fahrenheit -> Celsius is linear: |C(F) - C(c)| = (5/9)|F - c|, so delta = (9/5) eps
C = lambda F: (F - 32) * 5 / 9
print("C(100) =", round(C(100), 4), "| delta for eps = 0.05 C:", round(9 / 5 * 0.05, 4), "F")

# 3. The data live on a grid: days are integers, so the domain {1, ..., 3653} has no cluster points
d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
n = len(d)
print("domain = day numbers 1 ..", n, "| points of the domain within 0.5 of c = 100.3:",
      [k for k in range(1, n + 1) if 0 < abs(k - 100.3) < 0.5], "| within 0.5 of c = 100:",
      [k for k in range(1, n + 1) if 0 < abs(k - 100) < 0.5])

# 4. Stored values are rounded to 0.1 C: R(t) = round(t, 1) is a step function
vals = sorted(set(d.TMAX_C))
print("distinct stored TMAX values:", len(vals), "| smallest gaps between neighbours:",
      sorted(set(round(b - a, 1) for a, b in zip(vals, vals[1:])))[:4])
R = lambda t: math.floor(10 * t + 0.5) / 10           # round half up to 0.1
for h in [1e-2, 1e-4, 1e-8]:
    print(f"h = {h:g}: R(37.75 - h) = {R(37.75 - h)}, R(37.75 + h) = {R(37.75 + h)}")
for h in [1e-2, 1e-4, 1e-8]:
    print(f"h = {h:g}: R(37.8 - h) = {R(37.8 - h)}, R(37.8 + h) = {R(37.8 + h)}")
