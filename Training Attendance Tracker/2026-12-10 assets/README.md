Record-level CSV vs ClickHouse check (2026-12-10). Needs gen_sql.py, csv_map.py from ../2026-12-01 assets in the same folder.
1. python rec_sql.py <dir>            -> rec_eb.sql, rec_is.sql
2. pwsh odbc.ps1 rec_eb.sql ch_eb.tsv ; pwsh odbc.ps1 rec_is.sql ch_is.tsv   (DSN=Clickhouse)
3. python rec_cmp.py "<Training Evaluation dir>" <dir> <out.csv>
Aggregate PBIX check: compare.py (2026-12-01 assets) build-dax -> run with q.ps1 (2026-12-04 assets) under Windows PowerShell 5.1,
then strip [ ] from the "[col|n]" headers before "compare" mode (sed -E 's/\[([^]|]*\|[np])\]/\1/g').
