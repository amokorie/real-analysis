"""Section 2.5 Intervals: nested intervals from bisection, the interval a reading stands for,
and decimal expansions.  Run from ch02:  python code/s2_5_intervals.py"""
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
T = d["TMAX_C"].to_numpy()

# 1. Nested intervals by bisection: find c with "share of days with TMAX >= c" crossing 10%
share = lambda c: (T >= c).mean()
a, b = float(T.min()), float(T.max()) + 1          # share(a) = 1 >= 0.1 > share(b) = 0
print("I_0 = [", a, ",", b, "]")
for n in range(1, 21):
    m = (a + b) / 2
    if share(m) >= 0.10:
        a = m
    else:
        b = m
    if n in (1, 2, 3, 10, 20):
        print(f"I_{n} = [{a:.6f}, {b:.6f}], length {b - a:.2e}, share(a) = {share(a):.4f}, share(b) = {share(b):.4f}")
vals = sorted(set(float(v) for v in T))
print("largest recorded TMAX value <= a:", max(v for v in vals if v <= a), "| smallest > a:", min(v for v in vals if v > a))
near = [v for v in vals if 32 <= v <= 35]
print("recorded values in [32, 35]:", near, "-> in F:", [round(9 / 5 * v + 32, 2) for v in near])

# 2. A reading of 37.8 C (rounded to 0.1) stands for the interval [37.75, 37.85)
lo, hi = 37.75, 37.85
print("reading 37.8 C <-> interval [", lo, ",", hi, ") of length", round(hi - lo, 10))
print("in Fahrenheit: [", round(9 / 5 * lo + 32, 3), ",", round(9 / 5 * hi + 32, 3), ")")

# 3. Decimal digits as nested intervals: 1/7 = 0.142857...
x = 1 / 7
for n in range(1, 7):
    k = int(x * 10**n)
    print(f"n = {n}: 1/7 in [{k}/10^{n}, {k + 1}/10^{n}] = [{k / 10**n:.{n}f}, {(k + 1) / 10**n:.{n}f}]")
