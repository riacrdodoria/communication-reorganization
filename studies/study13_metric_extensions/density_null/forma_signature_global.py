"""Global test of the content signature: max |z| over the four label-free content channels x 17 lags (-120..+120 s),
real events vs rhythm-matched pseudo-events (the 100 sets of forma_density_null.py), pooled and per team. Corrects for having looked at
every channel and lag. Also lists every channel x lag with two-sided p < .05 before correction."""
import os, sys, numpy as np, pandas as pd
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(f"{HERE}/forma_density_null_by_team.py").read().split("\ndef run(a)")[0], "bt", "exec"))
CH = ["topic_entropy_res", "ret_res", "sem_shift", "novelty_res"]; SC = ["pooled", "A", "B"]
def scope(e, s): return e if s == "pooled" else sub(e, s)
def mat(e): s_ = signature(e); return np.array([s_[c] for c in CH])
def one(seed): e = make(1, seed); return [mat(scope(e, s)) for s in SC]
def main():
    with Pool(8) as p: res = p.map(one, range(100))
    glob, loc = [], []
    for i, s in enumerate(SC):
        o = mat(scope(real, s)); nul = np.array([r[i] for r in res]); al = np.concatenate([o[None], nul]); z = np.abs((al - al.mean(0)) / al.std(0)); mx = z.reshape(len(al), -1).max(1)
        a, b = np.unravel_index(z[0].argmax(), z[0].shape); glob.append(dict(scope=s, max_abs_z=round(mx[0], 2), channel=CH[a], lag=int(LAGS[b]), p_global=round(float((mx >= mx[0]).mean()), 3)))
        for a, c in enumerate(CH):
            for b, lg in enumerate(LAGS):
                v = nul[:, a, b]; p = 2 * min(np.sum(v >= o[a, b]) + 1, np.sum(v <= o[a, b]) + 1) / (v.size + 1)
                loc.append(dict(scope=s, channel=c, lag=int(lg), excess=round(o[a, b] - v.mean(), 3), p=round(min(1, p), 3)))
    G = pd.DataFrame(glob); L = pd.DataFrame(loc); print(G.to_string(index=False)); print(L[L.p < .05].to_string(index=False)); print(L[L.lag.isin([0, 30])].to_string(index=False)); print(L.groupby("scope").p.apply(lambda x: f"{(x < .05).sum()} of {x.size}"))
    G.to_csv(f"{CM.RES}/rhythm_signature_global.csv", index=False); L.to_csv(f"{CM.RES}/rhythm_signature_by_scope.csv", index=False)
if __name__ == "__main__": main()
