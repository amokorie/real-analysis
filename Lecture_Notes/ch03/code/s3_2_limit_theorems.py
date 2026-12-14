"""Section 3.2 Limit theorems: algebra of limits, squeeze, ratio test, and deaths = births x rate.
Run from ch03:  python code/s3_2_limit_theorems.py"""
from fractions import Fraction as F
import pandas as pd

# 1. Algebra of limits on x_n = (2n^2 + 3n)/(n^2 + 1) -> 2 and y_n = (n + 1)/n -> 1
x = lambda n: F(2 * n * n + 3 * n, n * n + 1)
y = lambda n: F(n + 1, n)
for n in [10, 100, 10000]:
    print(f"n = {n}: x_n = {float(x(n)):.6f}, y_n = {float(y(n)):.6f}, x_n*y_n = {float(x(n) * y(n)):.6f}, x_n/y_n = {float(x(n) / y(n)):.6f}")

# 2. Squeeze: |sin(n)/n| <= 1/n
import math
worst = max(range(1, 100001), key=lambda n: abs(math.sin(n)))
print(f"largest |sin n| for n <= 100000: n = {worst}, |sin n| = {abs(math.sin(worst)):.15f}, 1 - |sin n| = {1 - abs(math.sin(worst)):.2e}")
print("|sin n / n| at n = 10, 1000, 100000:", [round(abs(math.sin(n) / n), 8) for n in (10, 1000, 100000)])

# 3. Ratio test: x_n = n^5 / 2^n, ratio (1 + 1/n)^5 / 2 -> 1/2
r = lambda n: (1 + 1 / n) ** 5 / 2
first_below = next(n for n in range(1, 1000) if r(n) < 0.75)
print("least n with ratio x_(n+1)/x_n < 0.75:", first_below, "| x_n at n = 10, 50, 100:",
      [float(F(n**5, 2**n)) for n in (10, 50, 100)])
peak = max(range(1, 100), key=lambda n: F(n**5, 2**n))
print("largest term of n^5/2^n occurs at n =", peak, "value", float(F(peak**5, 2**peak)))

# 4. Data: deaths = births * rate / 1000 (limit of a product, finite version)
d = pd.read_excel("data/cdc_wonder_infant_national_by_year_2007_2024.xlsx", sheet_name="national_by_year")
d["exact_rate"] = 1000 * d.Deaths / d.Births
d["ratio_deaths"] = d.Deaths / d.Deaths.shift(1)
d["ratio_births"] = d.Births / d.Births.shift(1)
d["ratio_rate"] = d.exact_rate / d.exact_rate.shift(1)
d["check"] = (d.ratio_deaths - d.ratio_births * d.ratio_rate).abs()
print(d[["Year", "Deaths", "Births", "exact_rate", "ratio_deaths", "ratio_births", "ratio_rate"]].round(4).tail(6).to_string(index=False))
print("max |deaths ratio - births ratio * rate ratio| =", float(d.check.max()))
print("mean of the 17 year-over-year death ratios:", round(float(d.ratio_deaths.mean()), 5),
      "| deaths 2024 / deaths 2007:", round(float(d.Deaths.iloc[-1] / d.Deaths.iloc[0]), 5))
