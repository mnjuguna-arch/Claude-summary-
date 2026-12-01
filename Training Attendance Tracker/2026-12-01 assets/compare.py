"""Compare SurveyCTO 2026 evaluation CSVs with the Training Attendance Tracker model.

Usage: python compare.py <csv_dir> <scratch_dir> build-dax | compare <model_result_file> <out_csv>
"""
import csv, sys, os, json, re, collections
from datetime import datetime
sys.path.insert(0, sys.argv[2])
from csv_map import EB_MAP, IS_MAP
import gen_sql

CSV_DIR, SP, MODE = sys.argv[1], sys.argv[2], sys.argv[3]
FILES = {"Kenya 2026 Training Evaluation Tool": "Kenya 2026 Training Evaluation Tool_WIDE (5).csv",
         "Rwanda 2026 Training Evaluation Tool": "Rwanda 2026 Training Evaluation Tool_WIDE (1).csv",
         "Ethiopia 2026 Training Evaluation Tool": "Ethiopia 2026 Training Evaluation Tool_WIDE (4).csv",
         "Eldoret 2026 Training Evaluation Tool": "Eldoret 2026 Training Evaluation Tool_WIDE.csv"}
TABLES = {"training_evaluation_eb": (EB_MAP, dict(gen_sql.EB)), "training_evaluation_IS": (IS_MAP, dict(gen_sql.IS))}
MEAS = collections.defaultdict(list)
for m in json.load(open(os.path.join(SP, "measures.json"), encoding="utf-8")):
    if m["expression"].startswith("VAR"): MEAS[(m["table"], m["column"])].append(m["name"])

def positive_rule(col, kind):
    """Return (model DAX condition, csv predicate)."""
    if kind == "P":
        if col.startswith(("learn_yes", "peer_confident_areas")): return "= 1", lambda v: v == "1"
        if "relevan" in col: return '= "Very_relevant"', lambda v: v == "Very_relevant"
        if col.startswith("prior"): return '= "yes"', lambda v: v == "yes"
        return None, None
    if kind == "R": return "= 1", lambda v: v.isdigit() and int(v) >= 4
    k, key = kind
    want = {"true": "true", "false": "false", "1": "true", "0": "false"}[key]
    return "= 1", lambda v: v == want

def items():
    for t, (cmap, spec) in TABLES.items():
        for field, col in cmap.items():
            cond, pred = positive_rule(col, spec[col])
            if cond: yield t, field, col, cond, pred

if MODE == "build-dax":
    parts = []
    for t in TABLES:
        cols = []
        for tt, field, col, cond, _ in items():
            if tt != t: continue
            cols.append(f'"{col}|n", CALCULATE(COUNTROWS({t}), NOT ISBLANK({t}[{col}]))')
            cols.append(f'"{col}|p", CALCULATE(COUNTROWS({t}), {t}[{col}] {cond})')
        parts.append(f"EVALUATE SUMMARIZECOLUMNS({t}[survey_name], {', '.join(cols)})\n-----")
    open(os.path.join(SP, "compare.dax"), "w", encoding="utf-8").write("\n".join(parts))
    print("dax written"); sys.exit()

# ---- compare ----
model = {}   # (table, survey, col) -> (n, p)
txt = open(sys.argv[4], encoding="utf-8-sig").read().split("=====")
for t, block in zip(TABLES, txt):
    ls = [l for l in block.strip().splitlines() if l.strip()]
    hdr = ls[0].split(" | ")
    for l in ls[1:]:
        v = l.split(" | ")
        for h, x in zip(hdr[1:], v[1:]):
            col, k = h.rsplit("|", 1)
            model.setdefault((t, v[0], col), [0, 0])[0 if k == "n" else 1] = int(x) if x.isdigit() else 0

def ts(r):
    for f in ("%b %d, %Y %I:%M:%S %p", "%Y-%m-%d %H:%M:%S", "%d/%m/%Y %H:%M"):
        try: return datetime.strptime(r["SubmissionDate"], f)
        except ValueError: pass
    return datetime.min

out = []
for survey, fn in FILES.items():
    rows = list(csv.DictReader(open(os.path.join(CSV_DIR, fn), encoding="utf-8-sig")))
    latest = {}
    for r in rows:
        k = (r["unique_id"], r["num_training"])
        if k not in latest or ts(r) >= ts(latest[k]): latest[k] = r
    dedup = list(latest.values())
    for t, field, col, cond, pred in items():
        if field not in rows[0]: continue
        def stat(rs):
            a = [r[field] for r in rs if r[field].strip() != ""]
            return len(a), sum(1 for x in a if pred(x))
        rn, rp = stat(rows); dn, dp = stat(dedup)
        mn, mp = model.get((t, survey, col), (0, 0))
        if rn == 0 and mn == 0: continue
        pct = lambda p, n: round(p / n, 4) if n else None
        mpct, dpct = pct(mp, mn), pct(dp, dn)
        gap = None if mpct is None or dpct is None else round((mpct - dpct) * 100, 1)
        status = ("MATCH" if (mn == dn and mp == dp) else
                  "MISSING IN MODEL" if mn == 0 else
                  "NOT IN CSV" if dn == 0 else
                  "SMALL GAP" if gap is not None and abs(gap) < 1 else "GAP")
        out.append({"survey": survey, "section": "EB" if t.endswith("eb") else "IS", "csv_field": field, "model_column": col,
                    "report_measures": "; ".join(MEAS.get((t, col), [])),
                    "csv_raw_n": rn, "csv_raw_pct": pct(rp, rn), "csv_dedup_n": dn, "csv_dedup_pct": dpct,
                    "model_n": mn, "model_pct": mpct, "gap_pts_model_vs_dedup": gap, "status": status})
with open(sys.argv[5], "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
c = collections.Counter((o["survey"], o["status"]) for o in out)
for k in sorted(c): print(k, c[k])
