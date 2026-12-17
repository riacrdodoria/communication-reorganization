"""Table S1 of the supplement (markdown) from results_lshpure/lshpure_replication.csv: one row per headline statistic,
LSH-WD and pure LSH side by side (pooled, Team A, Team B; p in parentheses) and whether the direction is the same."""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__)); import lshpure_common as LP
T = pd.read_csv(f"{LP.RES}/lshpure_replication.csv")
def cell(g, sc):
    r = g[g.scope == sc]
    if r.empty: return "—"
    r = r.iloc[0]; v = f"{r.value:.2f}" if abs(r.value) >= 0.1 or r.value == 0 else f"{r.value:.3f}"
    return v + (f" ({r.p:.3f})" if pd.notna(r.p) else "")
out = ["| Statistic (null) | LSH-WD pooled | A | B | Pure LSH pooled | A | B | Same direction |", "|---|---|---|---|---|---|---|---|"]
for (sec, h), g in T.groupby(["section", "headline"], sort=False):
    w = g[g.substrate == "LSH-WD"]; p = g[g.substrate == "pure LSH"]
    dirs = {}
    for sc in ["pooled", "A", "B"]:
        for sub, gs in [("w", w), ("p", p)]:
            r = gs[gs.scope == sc]
            if not r.empty: dirs.setdefault(sc, {})[sub] = np.sign(r.iloc[0].value - r.iloc[0].ref)
    same = all(len(set(d.values())) == 1 for d in dirs.values() if len(d) == 2)
    null = g.iloc[0].null
    out.append(f"| {h} ({null}) | {cell(w, 'pooled')} | {cell(w, 'A')} | {cell(w, 'B')} | {cell(p, 'pooled')} | {cell(p, 'A')} | {cell(p, 'B')} | {'yes' if same else 'no'} |")
open(f"{LP.RES}/table_S1.md", "w").write("\n".join(out)); print("\n".join(out))
