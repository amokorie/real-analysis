"""Section 4.3 Extensions of the limit concept: one-sided limits of the CPI as a step function,
infinite limits, and limits at infinity.  Run from ch04:  python code/s4_3_extensions.py"""
import math
import pandas as pd

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna().reset_index(drop=True)
# S(t) = CPI of the month containing time t (t in years; month m of year y covers [y + (m-1)/12, y + m/12))
c["start"] = [int(m[:4]) + (int(m[5:]) - 1) / 12 for m in c.Month]
def S(t):
    k = c.start.searchsorted(t, side="right") - 1
    return float(c.CPI[k])
t0 = float(c.start[c.Month == "2008-11"].iloc[0])
for h in [0.01, 0.001, 1e-6]:
    print(f"h = {h:g}: S(t0 - h) = {S(t0 - h)}, S(t0 + h) = {S(t0 + h)}   (t0 = start of 2008-11)")
c["jump"] = c.CPI.diff()
big = c.loc[c.jump.abs().nlargest(3).index, ["Month", "jump"]]
print("largest jumps S(t0+) - S(t0-) at month starts:", [(m, round(float(j), 3)) for m, j in big.values])
c["rel"] = c.CPI.pct_change()
bigr = c.loc[c.rel.abs().nlargest(3).index, ["Month", "rel"]]
print("largest relative jumps:", [(m, f"{100 * float(r):+.2f}%") for m, r in bigr.values])

# Infinite limit: 1/x^2 -> +infinity as x -> 0;  least delta with 1/x^2 > alpha for 0 < |x| < delta
for alpha in [100, 1e6]:
    print(f"alpha = {alpha:g}: delta = 1/sqrt(alpha) = {1 / math.sqrt(alpha):g}; 1/(delta/2)^2 = {1 / (0.5 / math.sqrt(alpha)) ** 2:g}")

# Limit at infinity: model value of a January-1947 dollar, P(t) = e^(-g t), g = average log growth per year
g = math.log(c.CPI.iloc[-1] / c.CPI[0]) / (c.start.iloc[-1] - c.start[0])
print(f"average log growth g = {g:.5f} per year")
for eps in [0.1, 0.05, 0.01]:
    T = math.log(1 / eps) / g
    print(f"eps = {eps}: P(t) < eps for every t > {T:.1f} years after Jan 1947, i.e. after about {1947 + T:.0f}")
print(f"data: actual value of a Jan-1947 dollar in {c.Month.iloc[-1]} = {c.CPI[0] / c.CPI.iloc[-1]:.4f}; model P = {math.exp(-g * (c.start.iloc[-1] - c.start[0])):.4f}")
# rational function at infinity
f = lambda x: (3 * x**2 + x) / (x**2 + 1)
print("f(x) = (3x^2 + x)/(x^2 + 1) at x = 10, 1e3, 1e6:", [round(f(x), 8) for x in (10, 1e3, 1e6)])
