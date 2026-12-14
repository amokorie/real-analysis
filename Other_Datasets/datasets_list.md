# Datasets list for MTSC 461

Course datasets come from the course plan file (`mtsc_461_course_modules_schedule_capstone_rubrics.md`). Other relevant datasets are listed so later sections, labs, and capstone teams can use them.

## Course datasets (named in the course plan)

| Dataset | Source URL | Used in | Status |
|---|---|---|---|
| CDC WONDER Linked Birth / Infant Death Records, 2007–2024 (D69), national totals by year × mother's single race and × bridged race/Hispanic origin | https://wonder.cdc.gov/lbd-current.html | §1.1 lecture (`Lecture_Notes/ch01/data/cdc_wonder_infant_mortality_2007_2024.xlsx`) | Downloaded 2026-12-14 via the WONDER API; CDC data use restrictions accepted with your approval (https://wonder.cdc.gov/datause.html) |
| NOAA GHCN-Daily, station USW00013874 (Atlanta Hartsfield–Jackson), daily TMAX/TMIN/PRCP 2015–2024 and annual extremes 1930–2024 | https://noaa-ghcn-pds.s3.amazonaws.com/csv/by_station/USW00013874.csv | Ch. 2 (`ch02/data/noaa_ghcnd_atlanta_USW00013874.xlsx`); copies in `ch03/data/` (§3.3–3.4), `ch04/data/` (§4.1–4.2) and `ch05/data/` (all of Ch. 5, including PRCP in §5.6) | Downloaded 2026-12-14 (GHCN-Daily v3.35-upd-2026121318). U.S. government data; cite Menne et al. 2012 |
| FRED CPIAUCSL (CPI-U, all items, seasonally adjusted, monthly 1947-01 to 2026-11) | https://fred.stlouisfed.org/series/CPIAUCSL | Ch. 3 §3.5–3.7 (`ch03/data/fred_cpiaucsl_1947_2026.xlsx`); copies in `ch04/data/` (§4.3) and `ch05/data/` (§5.1, §5.4) | Downloaded 2026-12-14. Public domain (BLS). 2025-10 is blank in FRED |
| FRED SP500 (S&P 500 daily close) | https://fred.stlouisfed.org/series/SP500 | Named in the course plan | **Not redistributed.** FRED shows it as copyrighted by S&P Dow Jones Indices, "reproduction ... prohibited except with prior written permission", and offers only 10 years. Code may download it at run time for personal use; no .xlsx copy is shipped in the public e-text |

**Limit to note:** the CDC WONDER API returns national data only for vital statistics. State or county tables must be exported by hand from the WONDER web form (https://wonder.cdc.gov/wonder/help/wonder-api.html).

## Other relevant datasets

| Dataset | Source URL | Possible use | Status |
|---|---|---|---|
| IPEDS Institutional Characteristics, Directory file HD2023 (2023–24, Release 4), NCES. Public-domain U.S. government data. | https://nces.ed.gov/ipeds/datacenter/data/HD2023.zip | Sets/functions practice (UNITID → institution is injective; state is not), HBCU subsets, finite/countable sets | Downloaded 2026-12-14; trimmed to 6,059 active institutions in `Other_Datasets/ipeds_2023_institutions.xlsx` |
