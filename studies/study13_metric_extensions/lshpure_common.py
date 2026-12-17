"""Pure Last-Speaker-Holds (LSH) substrate for the supplement's replication of every headline statistic.
State at each 2 Hz sample = the speaker whose utterance onset was most recent, holding the floor until the next onset
(no reconstructed durations, no overlap, no empty state). The metrics in data/metrics_gorman_l8_lshpure were computed
from this series with the published parameters (60-s window, 1-s step, %DET L_min = 8, RMSE by the method of analogues,
eps 3, horizon 20 s); events are detected with the published rule (RMSE > meeting mean + 2.33 SD, 8-s clustering).
Outputs of the replication go to study13_metric_extensions/results_lshpure/."""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__)); import common as CM
sys.path.insert(0, CM.L); import gorman_reimpl as G

RES = f"{CM.L}/study13_metric_extensions/results_lshpure"; os.makedirs(RES, exist_ok=True)
GMP = f"{CM.L}/data/metrics_gorman_l8_lshpure"


def team_state_pure(mid):
    """2 Hz pure-LSH series: integer speaker index (1..n) of the most recent onset; (state, n_speakers).
    Same construction as study1_lsh_validation/compute_lsh_metrics.py (verified identical metrics)."""
    df = pd.read_csv(f"{CM.TXT}/{mid}_transcript.csv")
    d = df.dropna(subset=["onset_seconds", "speaker_id"]).sort_values("onset_seconds")
    sp = sorted(int(s) for s in d.speaker_id.unique()); idx = {s: i + 1 for i, s in enumerate(sp)}
    on = d.onset_seconds.to_numpy(float); who = np.array([idx[int(s)] for s in d.speaker_id])
    nt = int(np.ceil(on.max() / G.DT)) + 1; state = np.zeros(nt, dtype=np.int64)
    starts = np.floor(on / G.DT).astype(int)
    for k in range(len(on)):
        a = starts[k]; b = starts[k + 1] if k + 1 < len(on) else nt
        state[a:max(b, a + 1)] = who[k]
    return state[starts[0]:], len(sp)


def metrics_pure(mid):
    return pd.read_csv(f"{GMP}/{mid}_gorman.csv")


def detect(secs, rmse):
    """Published event rule on an RMSE series: onsets of clusters (gap > 8 s) of seconds above mean + 2.33 SD."""
    secs = np.asarray(secs, float); rmse = np.asarray(rmse, float)
    ok = ~np.isnan(rmse); thr = np.nanmean(rmse) + 2.33 * np.nanstd(rmse); hit = secs[ok & (rmse > thr)]
    if hit.size == 0: return np.array([])
    starts = [hit[0]] + [b for a, b in zip(hit[:-1], hit[1:]) if b - a > 8]
    return np.array(starts, float)


def events_pure(mid):
    m = metrics_pure(mid); return detect(m.second.to_numpy(float), m.rmse_g.to_numpy(float))


def events_wd(mid):
    m = CM.metrics(mid); return detect(m.second.to_numpy(float), m.rmse_g.to_numpy(float))


def entropy_series(state, maxbits, WIN=121, STEP=2):
    """%MaxEnt of the state distribution in a 121-sample (60.5-s) window, 1-s step (same as typology.entropy_series),
    normalized by maxbits: n speakers for the multi-speaker bitmask series, log2(n) for the pure-LSH series."""
    vals = np.unique(state)
    cs = {v: np.concatenate(([0], np.cumsum(state == v))) for v in vals}
    centers = np.arange(WIN // 2, state.size - WIN // 2, STEP); a = centers - WIN // 2; b = a + WIN
    H = np.zeros(centers.size)
    for v in vals:
        p = (cs[v][b] - cs[v][a]) / WIN; nz = p > 0; H[nz] -= p[nz] * np.log2(p[nz])
    return 100 * H / maxbits
