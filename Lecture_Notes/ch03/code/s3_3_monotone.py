"""Section 3.3 Monotone sequences: running records, Newton's square root recursion, and (1 + 1/n)^n.
Run from ch03:  python code/s3_3_monotone.py"""
from fractions import Fraction as F
import math
import pandas as pd

# 1. Running record of annual maximum temperature, Atlanta 1930-2024: increasing and bounded
a = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="annual_1930_2024")
rec = a.TMAX_max_C.cummax()
print("running record is increasing:", bool(rec.is_monotonic_increasing))
up = rec.diff().fillna(1) > 0
print("years the record rose:", [(int(y), float(v)) for y, v in zip(a.Year[up], rec[up])])
print("final value (sup of the sequence):", float(rec.iloc[-1]), "| an upper bound used: 60 C")
lows = a.TMIN_min_C.cummin()
print("running record low is decreasing:", bool(lows.is_monotonic_decreasing), "| inf:", float(lows.iloc[-1]),
      "| years it fell:", [(int(y), float(v)) for y, v in zip(a.Year[lows.diff().fillna(-1) < 0], lows[lows.diff().fillna(-1) < 0])])

# 2. x_1 = 2, x_(n+1) = (x_n + 2/x_n)/2: decreasing, bounded below by sqrt 2
x = F(2)
for n in range(1, 6):
    print(f"x_{n} = {float(x):.15f}, x_n^2 - 2 = {float(x * x - 2):.3e}")
    x = (x + 2 / x) / 2

# 3. e_n = (1 + 1/n)^n is increasing and bounded above by 3
e = lambda n: F(n + 1, n) ** n
print("increasing for n = 1..200:", all(e(n) < e(n + 1) for n in range(1, 200)))
for n in [1, 2, 10, 100, 1000]:
    print(f"e_{n} = {float(e(n)):.10f}")
print("math.e =", math.e, "| e - e_1000 =", f"{math.e - float(e(1000)):.3e}")
