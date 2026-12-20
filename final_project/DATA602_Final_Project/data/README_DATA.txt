DATA 602 — MAY 2025 BLS DATASET FOLDERS

RAW: data/raw/state_M2025_dl.xlsx
- Original BLS OEWS May 2025 state-level workbook, unchanged.
- Never overwrite, delete, or manually clean this original workbook.

PROCESSED: data/processed/data_scientists_states_2025_clean.csv
- Previously generated clean extract from the SAME workbook; filtered to Data Scientists (SOC 15-2051) and U.S. states.
- 49 state occupation records; 48 published annual mean wage estimates.
- Suppressed wage is blank, not zero.
- Contains original fields plus annual_mean_wage, annual_median_wage, state.
- Mean of 48 available state wage estimates: $113,084.58.
- This CSV is a saved analysis output; it is not the raw BLS file.

Source: https://www.bls.gov/oes/tables.htm
Raw file SHA256: e9590ec791fd2941341631f84ee6445d3df931c1ad5776b80ea07c9f89fba95d
