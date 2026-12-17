"""Data for Paper Forma v2.3 figures and text against the rhythm-matched null (null B of forma_density_null.py:
for each real event a turn onset from the same within-meeting decile of local turn rate; 100 sets).
(1) rhythm_stats.csv: the event battery, observed vs rhythm-matched pseudo-events (mean, SD, ratio, two-sided p).
(2) rhythm_fig3A.csv: event rate around agenda-stage onsets (15-s bins, relative to the meeting rate), real vs null band.
(3) rhythm_signature.csv: content/language channel signature at lags -120..+120 s, real minus null mean, 95 % band.
(4) ped_emo_signature_rhythm.csv, ped_decision_peth_rhythm.csv, ped_decision_after_rhythm.csv: the exploratory emotion
    and decision signals of the manuscript recomputed against the same null.
(5) rhythm_density_check.csv: why the surrogate null is not enough: share of anchors with a real event within +/-30 s
    for random utterance onsets, random clock times and surrogate events (100 draws each).
All outputs numeric; written to study13_metric_extensions/results/."""
import os, sys, re, json, numpy as np, pandas as pd
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, D); os.chdir(D)
src = open(f"{D}/event_null_battery.py").read()
exec(compile(src.split("obs = stats_for(")[0], "battery", "exec"))
exec(compile("LAGS =" + src.split("LAGS =")[1].split("so = signature(")[0], "sig", "exec"))
dn = open(f"{HERE}/forma_density_null.py").read()
exec(compile(dn.split('exec(compile(src, "battery", "exec"))')[1].split("def run(a)")[0], "dn", "exec"))
N = 100; OUT = CM.RES; SUR20 = json.load(open(f"{CM.RES}/surrogate_events.json")); CACHE = f"{CM.L}/data/semantic_cache"
def p2(o, v): v = np.asarray(v, float); return min(1, 2 * min(np.sum(v >= o) + 1, np.sum(v <= o) + 1) / (v.size + 1))
BINS = np.arange(-120, 121, 15)
def agenda_curve(evs):
    num = np.zeros(BINS.size - 1); den = np.zeros(BINS.size - 1)
    for m in MIDS:
        ev = np.asarray(evs[m], float); ag = np.array(P[m]["agenda"]); T = P[m]["T"]
        if ag.size == 0 or ev.size == 0: continue
        rate = ev.size / T
        for a in ag: num += np.histogram(ev - a, BINS)[0]; den += rate * 15 * np.array([(a + x) >= 0 and (a + y) <= T for x, y in zip(BINS[:-1], BINS[1:])])
    return num / np.maximum(den, 1e-9)
# emotions and decisions (same construction as emotion_decision_figdata.py and person_emotion_decision.py)
DEC = {"agreement": r"\b(fica combinado|t[aá] combinado|combinado ent[aã]o|ent[aã]o fica|fechado ent[aã]o|t[aá] fechado|fechou|ficou decidido|decidimos|vamos fazer assim|vamos seguir|ent[aã]o vamos|bora)\b",
       "commitment": r"\b(eu vou (fazer|mandar|ver|falar|ligar|marcar|preparar|enviar|organizar|montar|levantar|atualizar|conversar)|eu fa[cç]o|eu fico (com|respons[aá]vel)|deixa comigo|pode deixar|fica comigo|eu me comprometo|eu mando|eu vejo isso|eu resolvo)\b",
       "deadline": r"\b(at[eé] (segunda|ter[cç]a|quarta|quinta|sexta|amanh[aã]|semana que vem|a pr[oó]xima)|prazo|respons[aá]vel|pr[oó]ximo passo|to-?do|tarefa)\b"}
EMO = ["approval", "disapproval", "admiration", "optimism", "curiosity", "confusion", "realization"]
ZE = {}; DT = {}; UT = {}
for m in MIDS:
    tx = CM.transcript(m); tx = tx[tx.text.notna()].reset_index(drop=True); t = tx.onset_seconds.to_numpy(float); low = tx.text.astype(str).str.lower(); w = low.str.split().str.len().clip(lower=1).to_numpy(float)
    e = np.load(f"{CACHE}/{m}_emo.npz", allow_pickle=True); lab = list(e["labels"]); E = e["emo"][:, [lab.index(x) for x in EMO]]
    grid = np.arange(60, P[m]["T"] - 60, 5.0); a = np.searchsorted(t, grid - 60); b = np.searchsorted(t, grid + 60)
    cs = np.vstack([np.zeros((1, len(EMO))), np.cumsum(E * w[:, None], 0)]); cw = np.concatenate(([0], np.cumsum(w)))
    V = (cs[b] - cs[a]) / np.maximum(cw[b] - cw[a], 1)[:, None]; ZE[m] = (grid, (V - V.mean(0)) / V.std(0))
    DT[m] = {k: t[low.str.contains(v, regex=True).to_numpy()] for k, v in DEC.items()}; UT[m] = t
def emo_sig(evs):
    out = np.zeros((len(EMO), LAGS.size)); n = np.zeros(LAGS.size)
    for m, (grid, z) in ZE.items():
        for t0 in np.asarray(evs[m], float):
            k = np.searchsorted(grid, t0 + LAGS); ok = (k >= 0) & (k < grid.size); ok[ok] &= np.abs(grid[k[ok]] - (t0 + LAGS[ok])) <= 5
            out[:, ok] += z[k[ok]].T; n[ok] += 1
    return out / np.maximum(n, 1)
def peth(evs, k):
    num = np.zeros(BINS.size - 1); den = np.zeros(BINS.size - 1)
    for m in MIDS:
        d = DT[m][k]; T = P[m]["T"]; rate = d.size / T
        for t0 in np.asarray(evs[m], float):
            num += np.histogram(d - t0, BINS)[0]; den += rate * 15 * np.array([(t0 + a) >= 0 and (t0 + b) <= T for a, b in zip(BINS[:-1], BINS[1:])])
    return num / np.maximum(den, 1e-9)
def share_after(evs, k):
    hit = 0; n = 0
    for m in MIDS:
        d = DT[m][k]; ev = np.asarray(evs[m], float); n += d.size
        hit += sum(np.any((t0 - ev >= 0) & (t0 - ev <= 60)) for t0 in d) if ev.size else 0
    return hit / max(n, 1)
def near_share(anchors, targets):
    hit = 0; n = 0
    for m in MIDS:
        a = np.asarray(anchors[m], float); b = np.asarray(targets[m], float); n += a.size
        if a.size and b.size: hit += np.sum(np.min(np.abs(a[:, None] - b[None, :]), 1) <= 30)
    return hit / max(n, 1)
def one(seed):
    e = make(1, seed)
    return dict(stats=stats_for(e), curve=agenda_curve(e), sig=signature(e), emo=emo_sig(e), peth={k: peth(e, k) for k in DEC}, after={k: share_after(e, k) for k in DEC})
if __name__ == "__main__":
    with Pool(8) as pool: R = list(pool.imap_unordered(one, range(N)))
    obs = dict(stats=stats_for(real), curve=agenda_curve(real), sig=signature(real), emo=emo_sig(real), peth={k: peth(real, k) for k in DEC}, after={k: share_after(real, k) for k in DEC})
    # (1)
    rows = []
    for k in obs["stats"]:
        v = np.array([r["stats"][k] for r in R]); rows.append(dict(stat=k, observed=obs["stats"][k], null_mean=v.mean(), null_sd=v.std(), ratio=obs["stats"][k] / v.mean() if v.mean() else np.nan, p=p2(obs["stats"][k], v), lo=np.percentile(v, 2.5), hi=np.percentile(v, 97.5)))
    pd.DataFrame(rows).to_csv(f"{OUT}/rhythm_stats.csv", index=False); print(pd.DataFrame(rows).round(3).to_string(index=False))
    # (2)
    cv = np.array([r["curve"] for r in R]); lo, hi = np.percentile(cv, [2.5, 97.5], 0)
    pd.DataFrame(dict(bin_start=BINS[:-1], observed=obs["curve"], null_mean=cv.mean(0), lo=lo, hi=hi)).to_csv(f"{OUT}/rhythm_fig3A.csv", index=False)
    # (3)
    rows = []
    for c in obs["sig"]:
        arr = np.array([r["sig"][c] for r in R]); lo, hi = np.percentile(arr, [2.5, 97.5], 0)
        for j, lg in enumerate(LAGS): rows.append(dict(channel=c, lag=lg, observed=obs["sig"][c][j], null_mean=arr[:, j].mean(), lo=lo[j], hi=hi[j], excess=obs["sig"][c][j] - arr[:, j].mean(), p=p2(obs["sig"][c][j], arr[:, j])))
    SG = pd.DataFrame(rows); SG.to_csv(f"{OUT}/rhythm_signature.csv", index=False)
    for c in obs["sig"]: print(c, " ".join(f"{int(r.lag):+d}:{r.excess:+.2f}{'*' if r.p < .05 else ''}" for r in SG[SG.channel == c].itertuples() if r.lag % 30 == 0))
    # (4)
    em = np.array([r["emo"] for r in R]); rows = []
    for i, c in enumerate(EMO):
        lo, hi = np.percentile(em[:, i], [2.5, 97.5], 0)
        for j, lg in enumerate(LAGS): rows.append(dict(emotion=c, lag=lg, observed=obs["emo"][i, j], sur_mean=em[:, i, j].mean(), lo=lo[j], hi=hi[j], p=p2(obs["emo"][i, j], em[:, i, j])))
    EMS = pd.DataFrame(rows); EMS.to_csv(f"{OUT}/ped_emo_signature_rhythm.csv", index=False)
    for c in EMO: print(c, " ".join(f"{int(r.lag):+d}:{r.observed - r.sur_mean:+.2f}{'*' if r.p < .05 else ''}" for r in EMS[EMS.emotion == c].itertuples() if r.lag % 30 == 0))
    rows = []
    for k in DEC:
        s = np.array([r["peth"][k] for r in R]); lo, hi = np.percentile(s, [2.5, 97.5], 0)
        for j, a in enumerate(BINS[:-1]): rows.append(dict(kind=k, bin_start=a, observed=obs["peth"][k][j], sur_mean=s[:, j].mean(), lo=lo[j], hi=hi[j]))
    pd.DataFrame(rows).to_csv(f"{OUT}/ped_decision_peth_rhythm.csv", index=False)
    rows = []
    for k in DEC:
        v = np.array([r["after"][k] for r in R]); s20 = np.array([share_after({m: SUR20[m][j] for m in MIDS}, k) for j in range(20)])
        rows.append(dict(kind=k, observed=obs["after"][k], surrogate_mean=s20.mean(), ratio_surrogate=obs["after"][k] / s20.mean(), rhythm_mean=v.mean(), ratio_rhythm=obs["after"][k] / v.mean(), p_rhythm=p2(obs["after"][k], v)))
    print(pd.DataFrame(rows).round(3).to_string(index=False)); pd.DataFrame(rows).to_csv(f"{OUT}/ped_decision_after_rhythm.csv", index=False)
    # (5) density check: anchors = random utterance onsets / random clock times / surrogate events; target = real events
    rng = np.random.default_rng(7); rows = []
    for lab in ["random utterance", "random clock time", "surrogate event", "turn-onset pseudo-event", "rhythm-matched pseudo-event"]:
        v = []
        for s in range(N):
            if lab == "random utterance": anc = {m: rng.choice(UT[m], real[m].size, replace=UT[m].size < real[m].size) for m in MIDS}
            elif lab == "random clock time": anc = {m: rng.uniform(0, P[m]["T"], real[m].size) for m in MIDS}
            elif lab == "surrogate event":
                if s >= 20: break
                anc = {m: SUR20[m][s] for m in MIDS}
            elif lab == "turn-onset pseudo-event": anc = make(0, s)
            else: anc = make(1, s)
            v.append(near_share(anc, real))
        rows.append(dict(anchor=lab, share_with_real_event_within_30s=np.mean(v), sd=np.std(v), n_sets=len(v)))
    DC = pd.DataFrame(rows); DC["ratio_to_surrogate"] = DC.share_with_real_event_within_30s / DC.loc[DC.anchor == "surrogate event", "share_with_real_event_within_30s"].iloc[0]
    print(DC.round(3).to_string(index=False)); DC.to_csv(f"{OUT}/rhythm_density_check.csv", index=False)
