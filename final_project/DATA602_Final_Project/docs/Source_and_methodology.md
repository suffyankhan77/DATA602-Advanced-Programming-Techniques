# Source and methodology

Official BLS OEWS release: https://www.bls.gov/oes/tables.htm (May 2025 → State → XLSX).
Direct ZIP: https://www.bls.gov/oes/special-requests/oesm25st.zip
May 2025 state HTML index: https://www.bls.gov/oes/2025/may/oessrcst.htm

Filter OCC_CODE `15-2051`; keep only `PRIM_STATE` within 50 U.S. states; use TOT_EMP and A_MEAN. Explicitly preserve suppressed values as missing. Print row counts and list missing states. Calculate state-level mean/median/range/sample standard deviation. Compare ranks by A_MEAN and TOT_EMP; compute Pearson and Spearman based on complete case pairs only. Keep DC out of scope; do not compare state wage means to individual wages or use total employment as a measure of job vacancies. No causal claim.

