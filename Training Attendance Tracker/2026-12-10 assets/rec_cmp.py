"""Record-level CSV (KEY) vs ClickHouse (instance_uid) for every mapped evaluation variable.
Usage: python rec_cmp.py <csv_dir> <scratch_dir> <out_csv>"""
import csv, sys, os, collections
CSV_DIR, SP, OUT = sys.argv[1:4]
sys.path.insert(0, SP)
csv.field_size_limit(10**9)
import gen_sql
from csv_map import EB_MAP, IS_MAP
FILES = {"Kenya 2026 Training Evaluation Tool": "Kenya 2026 Training Evaluation Tool_WIDE (5).csv",
         "Rwanda 2026 Training Evaluation Tool": "Rwanda 2026 Training Evaluation Tool_WIDE (1).csv",
         "Ethiopia 2026 Training Evaluation Tool": "Ethiopia 2026 Training Evaluation Tool_WIDE (4).csv",
         "Eldoret 2026 Training Evaluation Tool": "Eldoret 2026 Training Evaluation Tool_WIDE.csv"}
P = gen_sql.P
def csv_pos(col, kind, v):
    if kind == P:
        if col.startswith(("learn_yes", "peer_confident_areas")): return v == "1"
        if "relevan" in col: return v == "Very_relevant"
        if col.startswith("prior"): return v == "yes"
        return None
    if kind == gen_sql.R: return v.isdigit() and int(v) >= 4
    want = {"true": "true", "false": "false", "1": "true", "0": "false"}[kind[1]]
    return v == want
def ch_pos(col, kind, v):
    if kind == P: return csv_pos(col, kind, v)
    return v == "1"
def load(t):
    rs = list(csv.DictReader(open(os.path.join(SP, f"ch_{t}.tsv"), encoding="utf-8-sig"), delimiter="\t", quoting=csv.QUOTE_NONE))
    return {r["instance_uid"]: r for r in rs}
CH = {"EB": load("eb"), "IS": load("is")}
SPEC = {"EB": (EB_MAP, dict(gen_sql.EB)), "IS": (IS_MAP, dict(gen_sql.IS))}
out = []; lost_rows = []
for survey, fn in FILES.items():
    rows = list(csv.DictReader(open(os.path.join(CSV_DIR, fn), encoding="utf-8-sig")))
    csv_keys = {r["KEY"].replace("uuid:", "") for r in rows}
    max_csv = max(r["SubmissionDate"] for r in rows)
    for sec, (cmap, spec) in SPEC.items():
        ch_s = {k: r for k, r in CH[sec].items() if r["survey_name"] == survey}
        for field, col in cmap.items():
            kind = spec[col]
            if field not in rows[0] or csv_pos(col, kind, "x") is None: continue
            s = collections.Counter()
            for r in rows:
                v = r[field].strip()
                if v == "": continue
                s["csv_answered"] += 1; s["csv_pos"] += csv_pos(col, kind, v)
                c = ch_s.get(r["KEY"].replace("uuid:", ""))
                if c is None: s["csv_only_not_in_ch"] += 1; continue
                cv = c[col]
                if cv in ("\\N", ""):
                    s["lost_null_in_ch"] += 1; lost_rows.append((survey, sec, field, col, r["KEY"], r.get("unique_id", ""), r["SubmissionDate"])); continue
                s["matched"] += 1
                if csv_pos(col, kind, v) != ch_pos(col, kind, cv): s["value_differs"] += 1
            for k, c in ch_s.items():
                if c[col] in ("\\N", ""): continue
                s["ch_answered"] += 1; s["ch_pos"] += ch_pos(col, kind, c[col])
                if k not in csv_keys: s["ch_only_newer"] += 1
            if not s["csv_answered"] and not s["ch_answered"]: continue
            pct = lambda p, n: round(p / n, 4) if n else None
            st = ("OK" if not s["lost_null_in_ch"] and not s["value_differs"] else
                  "VALUES DIFFER" if s["value_differs"] and not s["lost_null_in_ch"] else
                  "LOST IN CLICKHOUSE" if not s["value_differs"] else "LOST + VALUES DIFFER")
            out.append({"survey": survey, "section": sec, "csv_field": field, "model_column": col,
                        "csv_answered": s["csv_answered"], "csv_pct": pct(s["csv_pos"], s["csv_answered"]),
                        "clickhouse_answered": s["ch_answered"], "clickhouse_pct": pct(s["ch_pos"], s["ch_answered"]),
                        "matched_both": s["matched"], "value_differs": s["value_differs"],
                        "lost_null_in_clickhouse": s["lost_null_in_ch"], "lost_pct": pct(s["lost_null_in_ch"], s["csv_answered"]),
                        "csv_only_not_yet_in_clickhouse": s["csv_only_not_in_ch"],
                        "clickhouse_only_newer_than_csv": s["ch_only_newer"], "status": st})
with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
with open(OUT.replace(".csv", " - lost answers.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["survey", "section", "csv_field", "model_column", "KEY", "unique_id", "SubmissionDate"]); w.writerows(lost_rows)
c = collections.Counter((o["survey"].split()[0], o["section"], o["status"]) for o in out)
for k in sorted(c): print(k, c[k])
