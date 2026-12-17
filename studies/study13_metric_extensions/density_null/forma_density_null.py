"""Paper Forma event battery re-run against talk-density-preserving nulls.
Null A (turn onsets): pseudo-events at turn onsets drawn at random within the meeting, same count as real events.
Null B (rhythm-matched): for each real event, a turn onset drawn from the same within-meeting decile of local turn rate
(number of turn onsets in the 60 s centred on the time). 100 sets each. Statistics: event_null_battery.stats_for."""
import os, sys, numpy as np, pandas as pd
from multiprocessing import Pool
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, D); os.chdir(D)
src = open(f"{D}/event_null_battery.py").read().split("obs = stats_for(")[0]
exec(compile(src, "battery", "exec"))
K2 = 100
real = {m: EV[EV.mid == m].event_onset_s.to_numpy(float) for m in MIDS}
tons = {m: np.sort(TUm[m].t.to_numpy(float)) for m in MIDS}
def rate(m, t): x = tons[m]; t = np.asarray(t, float); return np.searchsorted(x, t + 30) - np.searchsorted(x, t - 30)
bins = {}
for m in MIDS:
    r_t = rate(m, tons[m]); q = np.quantile(r_t, np.linspace(0, 1, 11)); q[-1] += 1
    bt = np.clip(np.searchsorted(q, r_t, side="right") - 1, 0, 9); be = np.clip(np.searchsorted(q, rate(m, real[m]), side="right") - 1, 0, 9)
    bins[m] = (bt, be)
def make(kind, seed):
    rng = np.random.default_rng([kind, seed]); out = {}
    for m in MIDS:
        x = tons[m]; n = real[m].size
        if kind == 0: out[m] = rng.choice(x, n, replace=False) if n <= x.size else rng.choice(x, n)
        else:
            bt, be = bins[m]; out[m] = np.array([rng.choice(x[bt == b]) if np.any(bt == b) else rng.choice(x) for b in be])
    return out
def run(a): kind, seed = a; return kind, stats_for(make(kind, seed))
if __name__ == "__main__":
    obs = stats_for(real); res = {0: [], 1: []}
    with Pool(8) as p:
        for kind, s in p.imap_unordered(run, [(k, s) for k in (0, 1) for s in range(K2)]): res[kind].append(s)
    rows = []
    sur = pd.read_csv(f"{CM.RES}/evnull_stats.csv").set_index("stat")
    for k_ in obs:
        row = dict(stat=k_, observed=round(obs[k_], 3), surrogate=round(sur.loc[k_, "surrogate_mean"], 3), ratio_sur=round(sur.loc[k_, "ratio"], 2))
        for kind, lab in [(0, "turns"), (1, "rhythm")]:
            v = np.array([s[k_] for s in res[kind]]); row[lab] = round(v.mean(), 3); row[f"ratio_{lab}"] = round(obs[k_] / v.mean(), 2) if v.mean() else np.nan
            row[f"p_{lab}"] = round(min(1, 2 * min(np.sum(v >= obs[k_]) + 1, np.sum(v <= obs[k_]) + 1) / (K2 + 1)), 3)
        rows.append(row)
    out = pd.DataFrame(rows); pd.set_option("display.width", 250); print(out.to_string(index=False))
    out.to_csv(f"{CM.RES}/evnull_density_stats.csv", index=False)
