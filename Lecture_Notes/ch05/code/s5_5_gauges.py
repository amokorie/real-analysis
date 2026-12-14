"""Section 5.5 Continuity and gauges: delta-fine tagged partitions found by bisection (the proof of
the existence theorem), for a gauge built from the 2015 NOAA temperature curve and for delta(x) = x/2.
Run from ch05:  python code/s5_5_gauges.py"""
import math
import numpy as np
import pandas as pd

def fine_partition(a, b, delta, depth=60):
    """Bisect [a, b] until each piece [u, v] has a tag t in {u, (u+v)/2, v} with v - u < delta(t)...
    precisely: [u, v] is contained in (t - delta(t), t + delta(t))."""
    out, stack = [], [(a, b, 0)]
    while stack:
        u, v, k = stack.pop()
        tag = next((t for t in (u, (u + v) / 2, v) if t - delta(t) < u and v < t + delta(t)), None)
        if tag is not None:
            out.append((u, v, tag))
        elif k >= depth:
            raise RuntimeError("depth limit")
        else:
            m = (u + v) / 2
            stack += [(m, v, k + 1), (u, m, k + 1)]
    return sorted(out)

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
y = d.TMAX_C.to_numpy()[:365]
slopes = np.abs(np.diff(y))
eps = 1.0
def gauge(t):
    """delta(t) = eps / (largest slope within 1 day of t), capped at 1: the interpolated curve moves
    by less than eps on (t - delta, t + delta)."""
    i = int(min(max(math.floor(t) - 1, 0), len(slopes) - 1))
    near = slopes[max(i - 1, 0): i + 2].max()
    return min(1.0, eps / max(near, 1e-9))
P = fine_partition(1.0, 365.0, gauge)
lengths = np.array([v - u for u, v, _ in P])
print(f"gauge-fine partition of [1, 365]: {len(P)} subintervals, shortest {lengths.min():.4f}, longest {lengths.max():.4f} days")
dmin = min(gauge(t) for t in np.linspace(1, 365, 36401))
print(f"smallest gauge value on a fine grid: {dmin:.4f}; a uniform mesh with that width needs about {math.ceil(364 / dmin)} subintervals")

# Gauge delta(x) = x/2 on (0, 1], delta(0) = 1/4: tags near 0 must sit at 0
P2 = fine_partition(0.0, 1.0, lambda x: x / 2 if x > 0 else 0.25)
print("delta(x) = x/2 (delta(0) = 1/4):", [(round(u, 4), round(v, 4), round(t, 4)) for u, v, t in P2])
