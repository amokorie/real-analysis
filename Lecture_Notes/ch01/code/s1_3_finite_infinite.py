"""Section 1.3 Finite and Infinite Sets: counting keys, pairing N x N with N,
rates as rational numbers, and the size of the power set.

Run from the ch01 folder:  python code/s1_3_finite_infinite.py
"""
from fractions import Fraction
import pandas as pd

df = pd.read_excel("data/cdc_wonder_infant_mortality_2007_2024.xlsx", sheet_name="single_race")
df = df[df["MotherSingleRace"] != "Not Available"].reset_index(drop=True)

# 1. Index the finite key sets by initial segments {1, ..., n} of N
years = sorted(df["Year"].unique())
groups = sorted(df["MotherSingleRace"].unique())
year_ix = {y: i + 1 for i, y in enumerate(years)}       # bijection Years -> {1..8}
group_ix = {g: j + 1 for j, g in enumerate(groups)}     # bijection Groups -> {1..6}
print("|Years| =", len(years), "| |Groups| =", len(groups), "| |keys| =", len(df))

# 2. The diagonal pairing psi: N x N -> N
def psi(m, n):
    return (m + n - 2) * (m + n - 1) // 2 + m

def psi_inv(k):
    d = 1                                   # find the diagonal m + n - 1 = d containing k
    while d * (d + 1) // 2 < k:
        d += 1
    m = k - (d - 1) * d // 2
    return m, d + 1 - m

block = [(m, n) for m in range(1, 201) for n in range(1, 201)]
codes = [psi(m, n) for m, n in block]
print("psi injective on a 200x200 block:", len(set(codes)) == len(codes))
print("psi_inv(psi(m,n)) == (m,n) on the block:", all(psi_inv(psi(m, n)) == (m, n) for m, n in block))
print("psi hits every k in 1..20100:", set(range(1, 20101)) <= set(codes))
print("first codes:", [(k, psi_inv(k)) for k in range(1, 11)])

# 3. One integer ID per CDC key
ids = {(r.Year, r.MotherSingleRace): psi(year_ix[r.Year], group_ix[r.MotherSingleRace])
       for r in df.itertuples()}
print("distinct IDs:", len(set(ids.values())), "| largest ID:", max(ids.values()))
print("ID of (2024, 'White'):", ids[(2024, "White")], "-> decodes to", psi_inv(ids[(2024, "White")]))

# 4. Every rate is a rational number
r = df.iloc[0]
exact = Fraction(int(r.Deaths) * 1000, int(r.Births))
print(f"{r.Year} {r.MotherSingleRace}: exact rate = {exact} = {float(exact):.6f}; reported {r.RatePer1000}")
diffs = [abs(float(Fraction(int(x.Deaths) * 1000, int(x.Births))) - x.RatePer1000) for x in df.itertuples()]
print("largest |exact - reported| over all 48 rows:", round(max(diffs), 6))

# 5. Subsets of the key set (all possible filters)
print("number of subsets of the 48 keys: 2**48 =", 2 ** 48)
