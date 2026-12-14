"""Section 3.5 The Cauchy criterion: the oscillation of tails in CPI averages, the harmonic
sequence, and a contractive sequence.  Run from ch03:  python code/s3_5_cauchy.py"""
from fractions import Fraction as F
import math
import pandas as pd

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly")
jan = c[c.Month.str.endswith("-01")].reset_index(drop=True)          # January values, 1947-2026
y0, p0 = int(jan.Month[0][:4]), float(jan.CPI[0])
# g_n = average annual inflation (geometric) over the n years since January 1947
g = {int(m[:4]) - y0: (float(p) / p0) ** (1 / (int(m[:4]) - y0)) - 1 for m, p in zip(jan.Month[1:], jan.CPI[1:])}
N_max = max(g)
print(f"January CPI 1947 = {p0}, January {y0 + N_max} = {float(jan.CPI.iloc[-1])}, years n = 1..{N_max}")
for n in [1, 5, 10, 20, 40, N_max]:
    print(f"g_{n} = {100 * g[n]:.3f}% per year")
for N in [5, 10, 20, 40, 60]:
    osc = max(g[m] for m in g if m >= N) - min(g[m] for m in g if m >= N)
    print(f"N = {N}: max |g_m - g_n| over N <= m, n <= {N_max} is {100 * osc:.3f} percentage points")

# Harmonic numbers: H_2n - H_n >= 1/2 for every n, so (H_n) is not Cauchy
H = lambda n: sum(F(1, k) for k in range(1, n + 1))
for n in [1, 10, 100]:
    print(f"H_{2 * n} - H_{n} = {float(H(2 * n) - H(n)):.6f}")

# Contractive sequence: x_1 = 1, x_(n+1) = 1/(2 + x_n), constant C = 1/4, limit sqrt(2) - 1
x, L = [F(1)], math.sqrt(2) - 1
for _ in range(9):
    x.append(1 / (2 + x[-1]))
ratios = [float(abs(x[k + 1] - x[k]) / abs(x[k] - x[k - 1])) for k in range(1, 9)]
print("ratios |x_(n+2)-x_(n+1)| / |x_(n+1)-x_n|:", [round(r, 4) for r in ratios], "| all <= 1/4:", all(r <= 0.25 for r in ratios))
for n in [1, 5, 10]:
    bound = (F(1, 4) ** (n - 1) / (1 - F(1, 4))) * abs(x[1] - x[0])
    print(f"n = {n}: x_n = {float(x[n - 1]):.12f}, |x_n - L| = {abs(float(x[n - 1]) - L):.3e}, a priori bound = {float(bound):.3e}")
