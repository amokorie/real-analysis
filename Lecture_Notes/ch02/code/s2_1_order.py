"""Section 2.1 Algebraic and order properties: unit changes preserve or reverse order,
and solving an inequality is computing a set.  Run from ch02:  python code/s2_1_order.py"""
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
C = d["TMAX_C"]
F = 9 / 5 * C + 32                       # positive slope: order preserved
N = -C                                   # negative slope: order reversed

# 1. Order is preserved by x -> 9x/5 + 32 and reversed by x -> -x
argmax = lambda s: set(s.index[s == s.max()])          # the SET of days attaining the maximum
print("max TMAX:", C.max(), "C =", round(F.max(), 2), "F on", sorted(d.Date[list(argmax(C))].dt.date.astype(str)))
print("min TMAX:", C.min(), "C =", round(F.min(), 2), "F on", sorted(d.Date[list(argmax(-C))].dt.date.astype(str)))
print("argmax F == argmax C:", argmax(F) == argmax(C), "| argmax(-C) == argmin(C):", argmax(N) == set(C.index[C == C.min()]))

# 2. Solving 9C/5 + 32 >= 90  <=>  C >= 290/9 ; the solution set is a filter
c_star = (90 - 32) * 5 / 9
hot_F = set(d.index[F >= 90])
hot_C = set(d.index[C >= c_star])
print("threshold C* =", round(c_star, 4), "| days with TMAX >= 90 F:", len(hot_F), "| same set:", hot_F == hot_C)

# 3. Order and products: a <= b does not give a*c <= b*c when c < 0
a, b, c = 2.0, 5.0, -3.0
print("a<=b:", a <= b, "| a*c <= b*c with c<0:", a * c <= b * c)

# 4. Arithmetic-geometric mean inequality sqrt(ab) <= (a+b)/2 on (TMAX, TMIN) in Kelvin
K1, K2 = d["TMAX_C"] + 273.15, d["TMIN_C"] + 273.15
gap = (K1 + K2) / 2 - (K1 * K2) ** 0.5
print("AM-GM gap >= 0 on all", len(d), "days:", bool((gap >= 0).all()), "| zero only when TMAX = TMIN:",
      bool(((gap == 0) == (K1 == K2)).all()))
