"""Section 3.4 Subsequences and the Bolzano-Weierstrass Theorem: seasonal subsequences,
peaks and monotone subsequences, and subsequential limits.  Run from ch03:  python code/s3_4_subsequences.py"""
import bisect, math
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
T = d.TMAX_C.tolist()
n = len(T)

# 1. Two subsequences of the daily TMAX sequence: January 15 and July 15 of each year
jan = d[(d.Date.dt.month == 1) & (d.Date.dt.day == 15)].TMAX_C.tolist()
jul = d[(d.Date.dt.month == 7) & (d.Date.dt.day == 15)].TMAX_C.tolist()
print("Jan 15 subsequence:", jan, "| mean", round(sum(jan) / len(jan), 2))
print("Jul 15 subsequence:", jul, "| mean", round(sum(jul) / len(jul), 2))

# 2. Peaks: x_m is a peak if x_m >= x_k for every k > m
peaks, best = [], -math.inf
for m in range(n - 1, -1, -1):
    if T[m] >= best:
        peaks.append(m)
        best = T[m]
peaks.reverse()
print("number of peaks:", len(peaks), "| first peak:", d.Date[peaks[0]].date(), T[peaks[0]],
      "| peak values (non-increasing):", [T[m] for m in peaks][:8], "...")

# 3. Longest non-decreasing and non-increasing subsequences (patience sorting)
def longest_nondecreasing(seq):
    tails = []
    for v in seq:
        i = bisect.bisect_right(tails, v)
        tails[i:i + 1] = [v]
    return len(tails)
up, down = longest_nondecreasing(T), longest_nondecreasing([-v for v in T])
print(f"n = {n}, sqrt(n) = {math.sqrt(n):.1f}, longest non-decreasing subsequence: {up}, longest non-increasing: {down}")

# 4. Subsequential limits of x_n = (-1)^n + 1/n and of sin(n)
x = lambda k: (-1) ** k + 1 / k
print("x_(2k) at k = 10, 1000:", [round(x(2 * k), 6) for k in (10, 1000)], "| x_(2k-1):", [round(x(2 * k - 1), 6) for k in (10, 1000)])
record, hits = -2.0, []
for k in range(1, 400000):
    s = math.sin(k)
    if s > record:
        record = s
        hits.append((k, f"{1 - s:.2e}"))
print("indices where sin(k) sets a new high (k, 1 - sin k):", hits[-6:])
