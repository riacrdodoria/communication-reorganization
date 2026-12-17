"""Event signature of content/language channels at lag 0 (and ±30 s), real events vs rhythm-matched turn-onset pseudo-events."""
import os, sys, numpy as np, pandas as pd
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, D); os.chdir(D)
src = open(f"{D}/event_null_battery.py").read()
pre = src.split("obs = stats_for(")[0]; sig = "LAGS =" + src.split("LAGS =")[1].split("so = signature(")[0]
exec(compile(pre, "battery", "exec")); exec(compile(sig, "sig", "exec"))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "forma_density_null.py")).read().split("def run(a)")[0].split('exec(compile(src, "battery", "exec"))')[1], "dn", "exec"))
import json
SUR20 = json.load(open(f"{CM.RES}/surrogate_events.json"))
so = signature(real); N = 100
sr = [signature(make(1, s)) for s in range(N)]; ss = [signature({m: SUR20[m][k] for m in MIDS}) for k in range(20)]
rows = []
for c in ["novelty_res", "topic_entropy_res", "sem_shift", "ret_res", "sentiment", "collective", "question", "lsm_res", "ttr_res"]:
    for lg in (-30, 0, 30):
        j = list(LAGS).index(lg); o = so[c][j]; r = np.array([s[c][j] for s in sr]); u = np.array([s[c][j] for s in ss])
        rows.append(dict(channel=c, lag=lg, obs=round(o, 3), minus_sur=round(o - u.mean(), 3), minus_rhythm=round(o - r.mean(), 3),
                         p_rhythm=round(min(1, 2 * min(np.sum(r >= o) + 1, np.sum(r <= o) + 1) / (N + 1)), 3)))
out = pd.DataFrame(rows); print(out.to_string(index=False)); out.to_csv(f"{CM.RES}/evnull_density_signature.csv", index=False)
