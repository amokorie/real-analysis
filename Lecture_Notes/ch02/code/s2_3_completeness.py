"""Section 2.3 The completeness property: maxima of finite data sets versus suprema.
Run from ch02:  python code/s2_3_completeness.py"""
import pandas as pd

a = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="annual_1930_2024")

# 1. A finite set always contains its supremum: sup = max
S = a["TMAX_max_C"]
rec = a.loc[S == S.max(), "Year"].tolist()
print("sup of annual maxima 1930-2024 =", S.max(), "C, attained in", rec)
print("inf of annual minima 1930-2024 =", a["TMIN_min_C"].min(), "C, attained in",
      a.loc[a["TMIN_min_C"] == a["TMIN_min_C"].min(), "Year"].tolist())

# 2. Upper bounds: every u >= max S is an upper bound; nothing smaller is
u = S.max()
print("u is an upper bound:", bool((S <= u).all()), "| u - 0.1 is not:", bool((S <= u - 0.1).all()))

# 3. Running record R_n = max(S_1..S_n): nondecreasing; when does it change?
R = S.cummax()
changes = a.loc[R.diff().fillna(1) > 0, ["Year", "TMAX_max_C"]]
print("years setting a new record:", changes["Year"].tolist())

# 4. A set whose supremum is NOT attained: A = {1 - 1/n : n in N}
vals = [1 - 1 / n for n in range(1, 10**6 + 1)]
print("max over n <= 10^6 of 1 - 1/n:", max(vals), "| equals 1?", max(vals) == 1)

# 5. Missing data documentation: years with fewer than 365 TMAX values
print("years with < 365 days of TMAX:", a.loc[a["Days"] < 365, ["Year", "Days"]].values.tolist())
