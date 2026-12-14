# Datasets list for MTSC 461

Course datasets come from the course plan file (`mtsc_461_course_modules_schedule_capstone_rubrics.md`). Other relevant datasets are listed so later sections, labs, and capstone teams can use them.

## Course datasets (named in the course plan)

| Dataset | Source URL | Used in | Status |
|---|---|---|---|
| CDC WONDER Linked Birth / Infant Death Records, 2007–2024 (D69), national totals by year × mother's single race and × bridged race/Hispanic origin | https://wonder.cdc.gov/lbd-current.html | §1.1 lecture (`Lecture_Notes/ch01/data/cdc_wonder_infant_mortality_2007_2024.xlsx`) | Downloaded 2026-12-14 via the WONDER API; CDC data use restrictions accepted with your approval (https://wonder.cdc.gov/datause.html) |
| NOAA GHCN-Daily | https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily ; https://registry.opendata.aws/noaa-ghcn/ | Planned: Ch. 2–5 | Not yet downloaded |
| FRED CPIAUCSL (CPI) and SP500 | https://fred.stlouisfed.org/series/CPIAUCSL ; https://fred.stlouisfed.org/series/SP500 | Planned: Ch. 3–5 | Not yet downloaded |

**Limit to note:** the CDC WONDER API returns national data only for vital statistics. State or county tables must be exported by hand from the WONDER web form (https://wonder.cdc.gov/wonder/help/wonder-api.html).

## Other relevant datasets

| Dataset | Source URL | Possible use | Status |
|---|---|---|---|
| IPEDS Institutional Characteristics, Directory file HD2023 (2023–24, Release 4), NCES. Public-domain U.S. government data. | https://nces.ed.gov/ipeds/datacenter/data/HD2023.zip | Sets/functions practice (UNITID → institution is injective; state is not), HBCU subsets, finite/countable sets | Downloaded 2026-12-14; trimmed to 6,059 active institutions in `Other_Datasets/ipeds_2023_institutions.xlsx` |
