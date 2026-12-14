"""Section 2.2 Absolute value and the real line: residuals, the triangle inequality,
and epsilon-neighborhoods.  Run from ch02:  python code/s2_2_absolute_value.py"""
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
d["doy"] = d["Date"].dt.day_of_year
T = d["TMAX_C"]
N = d.groupby("doy")["TMAX_C"].transform("mean")       # 10-year day-of-year normal
P = T.shift(1)                                          # persistence forecast: yesterday's TMAX
ok = P.notna()

# 1. Data integrity: is TMAX >= TMIN every day?  (|TMAX - TMIN| = TMAX - TMIN then)
print("days with TMAX < TMIN:", int((d.TMAX_C < d.TMIN_C).sum()), "of", len(d))

# 2. Triangle inequality |T - P| <= |T - N| + |N - P|
lhs = (T - P).abs()[ok]
rhs = ((T - N).abs() + (N - P).abs())[ok]
print("triangle inequality holds on all", int(ok.sum()), "days:", bool((lhs <= rhs + 1e-12).all()))
print("days with equality (up to 1e-9):", int(((rhs - lhs).abs() < 1e-9).sum()))

# 3. Reverse triangle inequality ||a| - |b|| <= |a - b| with a = T - N, b = P - N
a, b = (T - N)[ok], (P - N)[ok]
print("reverse triangle inequality holds:", bool(((a.abs() - b.abs()).abs() <= (a - b).abs() + 1e-12).all()))

# 4. Mean absolute error of the two forecasts
print(f"MAE persistence: {lhs.mean():.3f} C | MAE normal: {(T - N).abs()[ok].mean():.3f} C")

# 5. epsilon-neighborhoods of the normal: share of days with |T - N| < eps
for eps in [1, 2, 5, 10]:
    print(f"eps = {eps:>2} C: share of days in V_eps(normal) = {((T - N).abs() < eps).mean():.3f}")
