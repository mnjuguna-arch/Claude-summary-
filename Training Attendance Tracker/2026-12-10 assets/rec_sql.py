import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_sql
from csv_map import EB_MAP, IS_MAP
P = gen_sql.P
for name, spec, cmap, table in (("eb", gen_sql.EB, EB_MAP, "trainingevaluationexistingbusiness"), ("is", gen_sql.IS, IS_MAP, "trainingevaluationideastagebusiness")):
    d = dict(spec); cols = sorted(set(cmap.values()))
    sel = ["t.instance_uid AS instance_uid", "t.survey_name AS survey_name", "toString(t.SubmissionDate) AS SubmissionDate"]
    for c in cols:
        sel.append(f"toString(t.`{c}`) AS `{c}`" if d[c] == P else f"{gen_sql.expr('t', c, d[c])} AS `{c}`")
    open(os.path.join(sys.argv[1], f"rec_{name}.sql"), "w").write("SELECT " + ",\n".join(sel) + f"\nFROM reporting.{table} t")
print("ok")
