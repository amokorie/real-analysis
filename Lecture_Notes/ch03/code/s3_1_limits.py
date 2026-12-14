"""Section 3.1 Sequences and their limits: epsilon-K tables and the CDC infant mortality sequence.
Run from ch03:  python code/s3_1_limits.py"""
import math
import pandas as pd

# 1. K(eps) for x_n = (3n + 2)/(n + 1) -> 3:  |x_n - 3| = 1/(n + 1) < eps  iff  n > 1/eps - 1
x = lambda n: (3 * n + 2) / (n + 1)
for eps in [0.1, 0.01, 0.001]:
    K = math.floor(1 / eps - 1) + 1
    tail_ok = all(abs(x(n) - 3) < eps for n in range(K, K + 100000))
    print(f"eps = {eps}: K = {K}, |x_K - 3| = {abs(x(K) - 3):.6f}, |x_(K-1) - 3| = {abs(x(K - 1) - 3):.6f}, next 100000 terms within eps: {tail_ok}")

# 2. (-1)^n has no limit: every candidate L is at distance >= 1 from x_n for infinitely many n
for L in [-1, 0, 0.5, 1]:
    far = [n for n in range(1, 11) if abs((-1) ** n - L) >= 1]
    print(f"L = {L}: n <= 10 with |(-1)^n - L| >= 1: {far}")

# 3. b^n -> 0 for b = 0.98824 (the geometric-mean annual factor from Section 1.2)
b = 0.98824
for eps in [0.5, 0.1, 0.01]:
    K = math.ceil(math.log(eps) / math.log(b))
    while b ** K >= eps:
        K += 1
    print(f"b = {b}, eps = {eps}: least K with b^K < eps is {K}")

# 4. The data: national infant mortality rate per 1000 births, 2007-2024
d = pd.read_excel("data/cdc_wonder_infant_national_by_year_2007_2024.xlsx", sheet_name="national_by_year")
r = dict(zip(d.Year, d.RatePer1000))
print("rates:", [f"{y}:{r[y]}" for y in d.Year])
for L in [5.5, 5.6]:
    for eps in [0.2, 0.1, 0.05]:
        ok = [y for y in d.Year if all(abs(r[z] - L) < eps for z in d.Year if z >= y)]
        print(f"L = {L}, eps = {eps}: first year after which every rate is within eps: {ok[0] if ok else 'none'}")
