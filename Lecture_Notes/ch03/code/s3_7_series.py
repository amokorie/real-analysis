"""Section 3.7 Introduction to infinite series: telescoping CPI log-changes, geometric series
(present value), harmonic and p-series.  Run from ch03:  python code/s3_7_series.py"""
from fractions import Fraction as F
import math
import pandas as pd

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna().reset_index(drop=True)
# 1. Telescoping: sum of log changes = log(last / first)
r = [math.log(c.CPI[k + 1] / c.CPI[k]) for k in range(len(c) - 1)]
print(f"{len(r)} log changes; sum = {sum(r):.12f}; log(CPI_last / CPI_first) = {math.log(c.CPI.iloc[-1] / c.CPI[0]):.12f}")
print(f"largest monthly log change {max(r):.5f} ({c.Month[r.index(max(r)) + 1]}), smallest {min(r):.5f} ({c.Month[r.index(min(r)) + 1]})")

# 2. Geometric series: $1 per year forever, discounted at rate i, is worth sum (1+i)^(-k), k >= 1, = 1/i
for i in [F(3, 100), F(5, 100)]:
    q = 1 / (1 + i)
    s = lambda n: sum(q**k for k in range(1, n + 1))
    print(f"i = {float(i):.2f}: partial sums at n = 10, 50, 200: {[round(float(s(n)), 4) for n in (10, 50, 200)]}, limit 1/i = {float(1 / i):.4f}")
# discount at the average monthly inflation 1947-2026
m = sum(r) / len(r)
q = math.exp(-m)
print(f"mean monthly log change m = {m:.6f}; sum of e^(-m k), k >= 1, = q/(1-q) = {q / (1 - q):.2f} months")

# 3. Harmonic series diverges; sum 1/n^2 converges to pi^2/6
H = 0.0
targets, k, out = [2, 5, 10, 15], 0, []
for n in range(1, 10**7):
    H += 1 / n
    if k < len(targets) and H > targets[k]:
        out.append((targets[k], n))
        k += 1
    if k == len(targets):
        break
print("least n with H_n > 2, 5, 10, 15:", out)
S2 = 0.0
for n in range(1, 100001):
    S2 += 1 / n**2
    if n in (10, 100, 1000, 100000):
        print(f"sum_(k<=n) 1/k^2 at n = {n}: {S2:.8f}, pi^2/6 - partial = {math.pi**2 / 6 - S2:.3e}, 1/n = {1 / n:.3e}")

# 4. The n-th term going to 0 is not enough: 1/sqrt(n) -> 0 but its partial sums exceed sqrt(n)
for n in [100, 10000]:
    print(f"n = {n}: sum 1/sqrt(k) = {sum(1 / math.sqrt(k) for k in range(1, n + 1)):.3f} >= sqrt(n) = {math.sqrt(n):.0f}")
