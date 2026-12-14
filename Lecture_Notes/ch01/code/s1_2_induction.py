"""Section 1.2 Mathematical Induction: recursive definitions, telescoping products, and
why finite data can suggest a pattern but cannot prove it.

Run from the ch01 folder:  python code/s1_2_induction.py
"""
import math
import pandas as pd
import sympy as sp

d = pd.read_excel("data/cdc_wonder_infant_national_by_year_2007_2024.xlsx",
                  sheet_name="national_by_year")
deaths = d["Deaths"].tolist()
rates = d["RatePer1000"].tolist()
n = len(deaths)

# 1. A running total defined recursively: S_1 = d_1, S_{k+1} = S_k + d_{k+1}
S = [deaths[0]]
for k in range(1, n):
    S.append(S[-1] + deaths[k])
print("S_n by recursion:", S[-1], "| by sum():", sum(deaths), "| equal:", S[-1] == sum(deaths))

# 2. Telescoping product: rate_n = rate_1 * q_1 * ... * q_{n-1}, where q_k = rate_{k+1}/rate_k
q = [rates[k + 1] / rates[k] for k in range(n - 1)]
print("rate_2024 =", rates[-1], "| rate_2007 * prod(q) =", round(rates[0] * math.prod(q), 10))

# 3. Years in which the rate went UP (q_k > 1)
up = [int(d["Year"][k + 1]) for k in range(n - 1) if q[k] > 1]
print("Years with an increase:", up)

# 4. Average annual factor and Bernoulli's inequality (1 + x)^m >= 1 + m x
m = n - 1                                  # 17 one-year steps, 2007 -> 2024
qbar = (rates[-1] / rates[0]) ** (1 / m)
x = qbar - 1
print("average annual factor:", round(qbar, 5), "| x =", round(x, 5))
print("(1+x)^17 =", round((1 + x) ** m, 5), ">= 1 + 17x =", round(1 + m * x, 5))

# 5. Evidence is not proof: n^2 - n + 41
first_fail = next(k for k in range(1, 100) if not sp.isprime(k * k - k + 41))
print("n^2 - n + 41 is prime for n = 1..", first_fail - 1, "; fails at n =", first_fail,
      "where the value is", first_fail**2 - first_fail + 41, "=", sp.factorint(first_fail**2 - first_fail + 41))

# 6. Checking a formula for many n is evidence; induction is proof
ok = all(sum(k * k for k in range(1, N + 1)) == N * (N + 1) * (2 * N + 1) // 6 for N in range(1, 2001))
print("sum of squares formula holds for N = 1..2000:", ok)
