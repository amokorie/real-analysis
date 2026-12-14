"""Build noaa_ghcnd_atlanta_USW00013874.xlsx from the GHCN-Daily by_station CSV."""
import sys, pandas as pd
src, out = sys.argv[1:3]
d = pd.read_csv(src, dtype={"M_FLAG": str, "Q_FLAG": str, "S_FLAG": str, "OBS_TIME": str})
d["DATE"] = pd.to_datetime(d["DATE"].astype(str))
t = d[d.ELEMENT.isin(["TMAX", "TMIN", "PRCP"])]
val = t.pivot_table(index="DATE", columns="ELEMENT", values="DATA_VALUE") / 10.0
qf = t.pivot_table(index="DATE", columns="ELEMENT", values="Q_FLAG", aggfunc="first")
daily = pd.DataFrame({
    "Date": val.index,
    "TMAX_C": val["TMAX"].values, "TMIN_C": val["TMIN"].values, "PRCP_mm": val["PRCP"].values,
})
for e in ["TMAX", "TMIN", "PRCP"]:
    daily[f"QFLAG_{e}"] = qf.reindex(val.index)[e].values if e in qf else None
daily = daily[(daily.Date >= "2015-01-01") & (daily.Date <= "2024-12-31")]
full = val.loc["1930":"2024"].copy()
full["Year"] = full.index.year
annual = full.groupby("Year").agg(TMAX_max_C=("TMAX", "max"), TMIN_min_C=("TMIN", "min"),
                                  TMAX_mean_C=("TMAX", "mean"), Days=("TMAX", "count")).reset_index()
annual["TMAX_mean_C"] = annual["TMAX_mean_C"].round(2)
about = pd.DataFrame({"Field": ["Source", "Station", "Variables", "Sheets", "Quality flags", "Accessed", "Citation", "Version", "Terms"],
  "Description": [
    "NOAA NCEI Global Historical Climatology Network - Daily (GHCN-Daily), via the NOAA Open Data Dissemination archive on AWS: https://noaa-ghcn-pds.s3.amazonaws.com/csv/by_station/USW00013874.csv",
    "USW00013874, ATLANTA HARTSFIELD-JACKSON INTL AP, GA (33.6297 N, 84.4422 W, 308.2 m)",
    "TMAX_C and TMIN_C: daily maximum and minimum temperature (degrees C, converted from tenths); PRCP_mm: precipitation (mm, converted from tenths)",
    "daily_2015_2024: every day 2015-01-01 to 2024-12-31; annual_1930_2024: yearly maximum of TMAX, minimum of TMIN, mean TMAX and number of days with TMAX",
    "QFLAG_* columns are blank when the value passed all NOAA quality checks",
    "2026-12-14",
    "Menne, M.J., I. Durre, R.S. Vose, B.E. Gleason, and T.G. Houston, 2012: An overview of the Global Historical Climatology Network-Daily Database. J. Atmos. Oceanic Technol., 29, 897-910, doi:10.1175/JTECH-D-11-00103.1",
    "GHCN-Daily Version 3.35-upd-2026121318, doi:10.7289/V5D21VHZ, accessed 2026-12-14",
    "U.S. government data; NOAA asks users to cite the sources above"]})
with pd.ExcelWriter(out) as w:
    daily.to_excel(w, sheet_name="daily_2015_2024", index=False)
    annual.to_excel(w, sheet_name="annual_1930_2024", index=False)
    about.to_excel(w, sheet_name="about", index=False)
print(daily.shape, annual.shape, daily.isna().sum().to_dict())
