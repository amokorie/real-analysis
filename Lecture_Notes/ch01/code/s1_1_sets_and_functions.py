"""Section 1.1 Sets and Functions: a public-health table seen as a function.

Run from the ch01 folder:  python code/s1_1_sets_and_functions.py
"""
from collections import Counter
import pandas as pd

df = pd.read_excel("data/cdc_wonder_infant_mortality_2007_2024.xlsx",
                   sheet_name="single_race")
df = df[df["MotherSingleRace"] != "Not Available"]      # keep years where the variable exists

# --- 1. The table as a set of ordered pairs (key, rate) ---------------------
f = {(int(r.Year), r.MotherSingleRace): float(r.RatePer1000)
     for r in df.itertuples()}
print("Rows in table:", len(df), "| keys in f:", len(f))   # equal => no key repeats

# --- 2. Domain and range ---------------------------------------------------
domain = set(f)
rng = set(f.values())
print("|D(f)| =", len(domain), "| |R(f)| =", len(rng))

# --- 3. Set operations on subsets of the domain ----------------------------
High = {k for k in domain if f[k] > 8}                 # rate above 8 per 1,000
Black = {k for k in domain if k[1] == "Black or African American"}
print("|High| =", len(High), "| |Black| =", len(Black))
print("|High ∩ Black| =", len(High & Black), "| |High \\ Black| =", len(High - Black))
print("High \\ Black =", sorted(High - Black))

# --- 4. Direct image and inverse image -------------------------------------
def image(func, E):
    return {func[x] for x in E}

def preimage(func, H):
    return {x for x in func if func[x] in H}

E2024 = {k for k in domain if k[0] == 2024}
img = image(f, E2024)
print("f(E2024): min =", min(img), "max =", max(img))
H = {v for v in rng if v >= 10}                           # H = R(f) ∩ [10, ∞)
print("f^-1([10, inf)) =", sorted(preimage(f, H)))

# --- 5. Is f injective? -----------------------------------------------------
repeats = {v: [k for k in domain if f[k] == v] for v, c in Counter(f.values()).items() if c > 1}
print("Repeated values:", repeats)

# --- 6. The projection p(year, race) = year --------------------------------
years = {k[0] for k in domain}
print("p is surjective onto", min(years), "-", max(years), ":", years == set(range(2017, 2025)))
print("p injective?", len(domain) == len(years))

# --- 7. A shifting domain: the bridged-race variable -----------------------
b = pd.read_excel("data/cdc_wonder_infant_mortality_2007_2024.xlsx",
                  sheet_name="bridged_race_hispanic")
cats = lambda y: set(b.loc[b["Year"] == y, "MotherBridgedRaceHispanicOrigin"])
print("Categories in 2016 but not 2024:", sorted(cats(2016) - cats(2024)))
print("Categories in 2024 but not 2016:", sorted(cats(2024) - cats(2016)))

# --- 8. Ratio of Black to White rates by year ------------------------------
for y in sorted(years):
    print(y, round(f[(y, "Black or African American")] / f[(y, "White")], 2))
