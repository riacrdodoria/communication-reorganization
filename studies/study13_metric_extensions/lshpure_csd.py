"""Rise of %DET variance before reorganization events under pure LSH, with the surrogate-event comparison of
csd_tautology.py (same indicator, same baselines, 10 run-shuffled pure-LSH series per meeting with %DET and RMSE
recomputed and events re-detected). Worker i of n (python lshpure_csd.py i n); --merge writes
results_lshpure/csd_tautology.csv and results_lshpure/csd_tautology_summary.txt."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__)); import common as CM, lshpure_common as LP
import csd_tautology as CT
from typology import shuffled
NSUR = 10
if sys.argv[1] == "--merge":
    D = pd.concat([pd.read_csv(f"{LP.RES}/{f}") for f in sorted(os.listdir(LP.RES)) if f.startswith("csd_w")], ignore_index=True).sort_values("mid")
    D.to_csv(f"{LP.RES}/csd_tautology.csv", index=False); D["all_d"] = D.all_ev - D.all_base; D["iso_d"] = D.iso_ev - D.iso_base
    L = [f"Pure LSH. Events re-detected: {D.n_events.sum()}; surrogate series yield {D.sur_n_events.mean():.1f} events per meeting vs {D.n_events.mean():.1f} observed",
         "Rise of %DET variance before events (Kendall tau, event minus baseline; meeting means):"]
    for k, lab in [("all", "all events"), ("iso", "isolated events (no event in the previous 4 min)")]:
        d = D[f"{k}_d"]; s = D[f"sur_{k}"]
        L.append(f"  {lab:<48} observed {d.mean():+.3f} (>0 in {int((d>0).sum())}/{d.notna().sum()}, p={CT.wp(d):.1e}) | surrogate events {s.mean():+.3f} (p vs 0 {CT.wp(s):.1e}) | observed minus surrogate {np.nanmean(d-s):+.3f} (p={CT.wp(d-s):.1e})")
    L.append(f"  isolated events per meeting: {D.iso_n.mean():.1f}")
    open(f"{LP.RES}/csd_tautology_summary.txt", "w").write("\n".join(L)); print("\n".join(L)); sys.exit()
i, n = int(sys.argv[1]), int(sys.argv[2]); rows = []
for m in CM.meetings()[i::n]:
    st, nsp = LP.team_state_pure(m); secs, det, rmse = CT.metrics_from_state(st); ev = LP.detect(secs, rmse); r = dict(mid=m, n_events=ev.size)
    for iso in (False, True):
        te, tb, k_ = CT.contrast(secs, det, ev, iso); k = "iso" if iso else "all"; r.update({f"{k}_ev": te, f"{k}_base": tb, f"{k}_n": k_})
    sur = {"all": [], "iso": []}; nsev = []
    for s in range(NSUR):
        ss, sd, sr = CT.metrics_from_state(shuffled(st)); se = LP.detect(ss, sr); nsev.append(se.size)
        for iso in (False, True):
            te, tb, k_ = CT.contrast(ss, sd, se, iso); sur["iso" if iso else "all"].append(te - tb if k_ else np.nan)
    r.update(sur_all=np.nanmean(sur["all"]), sur_iso=np.nanmean(sur["iso"]), sur_n_events=np.mean(nsev)); rows.append(r)
    pd.DataFrame(rows).to_csv(f"{LP.RES}/csd_w{i}.csv", index=False); print(m, r["n_events"], flush=True)
