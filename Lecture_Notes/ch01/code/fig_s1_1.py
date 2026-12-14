"""Figure for Section 1.1: infant mortality rate by mother's single race, 2017-2024."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_excel("data/cdc_wonder_infant_mortality_2007_2024.xlsx", sheet_name="single_race")
df = df[df["MotherSingleRace"] != "Not Available"]
fig, ax = plt.subplots(figsize=(8, 4.5))
for race, g in df.groupby("MotherSingleRace"):
    ax.plot(g["Year"], g["RatePer1000"], marker="o", label=race)
ax.set_xlabel("Year of infant death")
ax.set_ylabel("Infant deaths per 1,000 live births")
ax.set_title("U.S. infant mortality by mother's single race (CDC WONDER)")
ax.legend(fontsize=8, loc="center left", bbox_to_anchor=(1, 0.5))
fig.tight_layout()
fig.savefig("figures/s1_1_rates_by_race.png", dpi=150)
print("saved")
