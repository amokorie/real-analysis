"""Section 3.6 Properly divergent sequences: the CPI and the value of a dollar, geometric growth,
and slow divergence of log n and sqrt n.  Run from ch03:  python code/s3_6_divergent.py"""
import math
import pandas as pd

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna()
first, last = c.iloc[0], c.iloc[-1]
print(f"CPI {first.Month} = {first.CPI}, CPI {last.Month} = {last.CPI}, ratio = {last.CPI / first.CPI:.4f}")
dec = (c.CPI.diff() < 0).sum()
print(f"months with a decrease: {dec} of {len(c) - 1} changes between consecutive available months (CPI is not monotone)")
# Each time the CPI first reaches 2^k times its January 1947 value
for k in range(1, 4):
    hit = c[c.CPI >= first.CPI * 2**k].iloc[0]
    print(f"first month with CPI >= {2**k} x {first.CPI}: {hit.Month} (CPI {hit.CPI})")
# purchasing power of a January-1947 dollar
print(f"value in {last.Month} of 1 January-1947 dollar, in 1947 dollars: {first.CPI / last.CPI:.4f}")

# Geometric model x_n = a b^n with b > 1 is properly divergent: least n with x_n > M
a, b = 100.0, 1.03
for M in [1e3, 1e6, 1e9]:
    n = math.ceil(math.log(M / a) / math.log(b))
    while a * b**n <= M:
        n += 1
    print(f"b = {b}: least n with 100*b^n > {M:.0e} is {n}")

# Slow divergence: least n with log n > M, and with sqrt n > M
for M in [5, 10, 20]:
    print(f"M = {M}: least n with sqrt(n) > M is {M * M + 1}; least n with ln(n) > M is {math.floor(math.exp(M)) + 1:,}")
