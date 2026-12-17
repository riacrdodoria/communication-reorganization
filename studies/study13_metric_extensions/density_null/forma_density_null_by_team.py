"""Per-team version of forma_density_null.py: battery statistics and two content-signature channels for each team,
real events vs surrogate events (20-set file, as in the manuscript), turn-onset and rhythm-matched pseudo-events."""
import os, sys, json, numpy as np, pandas as pd
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, D); os.chdir(D)
src = open(f"{D}/event_null_battery.py").read()
exec(compile(src.split("obs = stats_for(")[0], "battery", "exec"))
exec(compile("LAGS =" + src.split("LAGS =")[1].split("so = signature(")[0], "sig", "exec"))
dn = open(f"{HERE}/forma_density_null.py").read()
exec(compile(dn.split('exec(compile(src, "battery", "exec"))')[1].split("def run(a)")[0], "dn", "exec"))
K2 = 100; SUR20 = json.load(open(f"{CM.RES}/surrogate_events.json"))
TEAMS = {t: [m for m in MIDS if CM.team(m) == t] for t in "AB"}
def sub(evs, t): return {m: evs[m] for m in TEAMS[t]}
def run(a):
    kind, seed = a; e = make(kind, seed); return kind, {t: stats_for(sub(e, t)) for t in "AB"}
def runsig(seed):
    e = make(1, seed); return {t: signature(sub(e, t)) for t in "AB"}
if __name__ == "__main__":
    with Pool(8) as p:
        res = list(p.imap_unordered(run, [(k, s) for k in (0, 1) for s in range(K2)]))
        sigr = list(p.imap_unordered(runsig, range(100)))
    obs = {t: stats_for(sub(real, t)) for t in "AB"}
    sur = {t: [stats_for({m: SUR20[m][k] for m in TEAMS[t]}) for k in range(20)] for t in "AB"}
    p2 = lambda o, v: round(min(1, 2 * min(np.sum(v >= o) + 1, np.sum(v <= o) + 1) / (len(v) + 1)), 3)
    rows = []
    for t in "AB":
        for k_ in obs[t]:
            o = obs[t][k_]; row = dict(team=t, stat=k_, observed=round(o, 3))
            v = np.array([s[k_] for s in sur[t]]); row["ratio_sur"] = round(o / v.mean(), 2) if v.mean() else np.nan
            for kind, lab in [(0, "turns"), (1, "rhythm")]:
                v = np.array([r[1][t][k_] for r in res if r[0] == kind]); row[f"ratio_{lab}"] = round(o / v.mean(), 2) if v.mean() else np.nan; row[f"p_{lab}"] = p2(o, v)
            rows.append(row)
    out = pd.DataFrame(rows); pd.set_option("display.width", 250); print(out.to_string(index=False)); out.to_csv(f"{CM.RES}/evnull_density_stats_by_team.csv", index=False)
    rows = []
    for t in "AB":
        so = signature(sub(real, t)); ss = [signature({m: SUR20[m][k] for m in TEAMS[t]}) for k in range(20)]
        for c in ["topic_entropy_res", "ret_res", "sem_shift"]:
            for lg in (0, 30):
                j = list(LAGS).index(lg); o = so[c][j]; r = np.array([s[t][c][j] for s in sigr]); u = np.array([s[c][j] for s in ss])
                rows.append(dict(team=t, channel=c, lag=lg, minus_sur=round(o - u.mean(), 3), minus_rhythm=round(o - r.mean(), 3), p_rhythm=p2(o, r)))
    out = pd.DataFrame(rows); print(out.to_string(index=False)); out.to_csv(f"{CM.RES}/evnull_density_signature_by_team.csv", index=False)
