"""Surrogate reorganization events on the pure-LSH substrate: for every meeting, 20 run-shuffled pure-LSH series
(same runs, random order), %DET and RMSE recomputed, events re-detected with the published rule. Times only.
Worker i of n handles every n-th remaining meeting (python lshpure_surrogates.py i n); merge with --merge.
Output: results_lshpure/surrogate_events.json {mid: [[onsets], ...]}"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); import common as CM, lshpure_common as LP
from csd_tautology import metrics_from_state
from typology import shuffled
K = 20; MAIN = f"{LP.RES}/surrogate_events.json"
if sys.argv[1] == "--merge":
    res = json.load(open(MAIN)) if os.path.exists(MAIN) else {}
    for f in [x for x in os.listdir(LP.RES) if x.startswith("surrogate_events_w")]:
        res.update(json.load(open(f"{LP.RES}/{f}"))); os.remove(f"{LP.RES}/{f}")
    json.dump(res, open(MAIN, "w")); print(len(res), "meetings"); sys.exit()
i, n = int(sys.argv[1]), int(sys.argv[2]); done = json.load(open(MAIN)) if os.path.exists(MAIN) else {}
todo = [m for m in CM.meetings() if not (m in done and len(done[m]) >= K)][i::n]; out = f"{LP.RES}/surrogate_events_w{i}.json"; res = {}
for m in todo:
    st, _ = LP.team_state_pure(m); res[m] = []
    for _ in range(K):
        s, d, r = metrics_from_state(shuffled(st)); res[m].append(LP.detect(s, r).tolist())
    json.dump(res, open(out, "w")); print(m, np.mean([len(x) for x in res[m]]), flush=True)
