"""Replication of the manuscript's headline statistics under the pure Last-Speaker-Holds substrate (supplement).
The same code computes every statistic on both substrates: LSH-WD (word-timed durations; the series of the manuscript)
and pure LSH (last speaker holds until the next onset). What changes between substrates is the team-state series, the
three metrics, the reorganization events and the surrogate events; the anchors that take no metric input (agenda onsets,
floor states, turns and questions, content channels, centralization blocks, roles) are the same under both.
Sections: Study 2 (bimodality; excursions vs the run-order shuffle; fixed-point relocation and periodicity), Study 3
(event-anchored statistics vs surrogate events; content at events; centralization; review vs IDS; event pairing;
%DET-variance rise before events), Study 4 (trajectories, lag-1 alternation with its permutation null, midpoint step).
Output: results_lshpure/lshpure_replication.csv (long), results_lshpure/lshpure_replication_summary.txt (side by side)."""
import sys, os, json, numpy as np, pandas as pd
from scipy.stats import wilcoxon, spearmanr, kendalltau, skew, kurtosis
import statsmodels.formula.api as smf, statsmodels.api as sm
sys.path.insert(0, os.path.dirname(__file__)); import common as CM, lshpure_common as LP
from typology import shuffled
from system_cuts import periodic_p, eta2
import csd_tautology as CT
rng = np.random.default_rng(2026); R_ = CM.RES
P = json.load(open(f"{R_}/partitions_bounds.json")); TU = pd.read_csv(f"{R_}/seqdyn_turns.csv"); G = pd.read_csv(f"{R_}/channels_grid.csv")
B4 = pd.read_csv(f"{R_}/floor_cycle_T4_blocks.csv"); Wk = CM.week_map(); MIDS = CM.meetings(); TEAM = {m: CM.team(m) for m in MIDS}
TUm = {m: TU[TU.mid == m] for m in MIDS}; TA = [m for m in MIDS if TEAM[m] == "A"]; TB = [m for m in MIDS if TEAM[m] == "B"]
SCOPES = [("pooled", MIDS), ("A", TA), ("B", TB)]
def near(a, b): a = np.asarray(a, float); b = np.asarray(b, float); return np.min(np.abs(a[:, None] - b[None, :]), 1) if a.size and b.size else np.full(a.size, 1e9)
def wp(x): x = np.asarray(x, float); x = x[~np.isnan(x)]; return wilcoxon(x).pvalue if len(x) > 5 and np.any(x != 0) else np.nan
def rankp(null, obs, high=True): null = np.asarray(null, float); return (np.sum(null >= obs) + 1) / (null.size + 1) if high else (np.sum(null <= obs) + 1) / (null.size + 1)

# ---------------- substrates
SUB = {}
S = {m: CM.team_state(m) for m in MIDS}
SUB["LSH-WD"] = dict(state={m: S[m][0] for m in MIDS}, maxbits={m: float(S[m][1]) for m in MIDS}, metrics={m: CM.metrics(m) for m in MIDS},
                     events={m: LP.events_wd(m) for m in MIDS}, sur=json.load(open(f"{R_}/surrogate_events.json")))
S = {m: LP.team_state_pure(m) for m in MIDS}; fp = f"{LP.RES}/surrogate_events.json"; SURP = json.load(open(fp)) if os.path.exists(fp) else {}
SUB["pure LSH"] = dict(state={m: S[m][0] for m in MIDS}, maxbits={m: float(np.log2(S[m][1])) for m in MIDS}, metrics={m: LP.metrics_pure(m) for m in MIDS},
                       events={m: LP.events_pure(m) for m in MIDS}, sur=SURP)
EVpub = CM.events(); mism = sum(int(not np.array_equal(np.sort(EVpub[EVpub.mid == m].event_onset_s.to_numpy(float)), np.sort(SUB["LSH-WD"]["events"][m]))) for m in MIDS)
print(f"events: LSH-WD {sum(len(v) for v in SUB['LSH-WD']['events'].values())} (published {len(EVpub)}; meetings differing from the published list: {mism}) | pure LSH {sum(len(v) for v in SUB['pure LSH']['events'].values())}", flush=True)
for k, v in SUB.items(): v["has_sur"] = all(m in v["sur"] and len(v["sur"][m]) >= 20 for m in MIDS); print(k, "surrogate events complete:", v["has_sur"], flush=True)

rows = []
def add(section, headline, sub, scope, value, p, unit, null, ref):
    rows.append(dict(section=section, headline=headline, substrate=sub, scope=scope, value=value, p=p, unit=unit, null=null, ref=ref))

# ---------------- Study 2
def sarle(x):
    x = np.asarray(x, float); x = x[~np.isnan(x)]; n = x.size
    return (skew(x, bias=False) ** 2 + 1) / (kurtosis(x, bias=False) + 3 * (n - 1) ** 2 / ((n - 2) * (n - 3)))
def peaks_excursions(ent, K=2.0, Wd=90, SEP=60):
    thr = ent.mean() + K * ent.std(ddof=1); cand = [(i, ent[i]) for i in range(1, ent.size - 1) if ent[i] > thr and ent[i] >= ent[i - 1] and ent[i] >= ent[i + 1]]
    cand.sort(key=lambda x: -x[1]); kept = []
    for i, v in cand:
        if all(abs(i - x) >= SEP for x in kept): kept.append(i)
    return [ent[i + 1:i + Wd + 1].mean() - ent[i - Wd:i].mean() for i in kept if i - Wd >= 0 and i + Wd < ent.size]
NS = 200
for sub, D in SUB.items():
    print("Study 2", sub, flush=True)
    for sc, ms in SCOPES:
        add("S2", "Sarle bimodality coefficient of pooled %MaxEnt (< .555 = unimodal)", sub, sc, sarle(np.concatenate([D["metrics"][m].entropy_g.to_numpy() for m in ms])), np.nan, "BC", "threshold .555", .555)
    E = {m: LP.entropy_series(D["state"][m], D["maxbits"][m]) for m in MIDS}
    obs = {m: peaks_excursions(E[m]) for m in MIDS}; obs_sd = {m: E[m].std() for m in MIDS}
    nul = []  # per corpus: per meeting excursions
    for k in range(NS):
        nul.append({m: (lambda e: (peaks_excursions(e), e.std()))(LP.entropy_series(shuffled(D["state"][m]), D["maxbits"][m])) for m in MIDS})
    for sc, ms in SCOPES:
        od = [d for m in ms for d in obs[m]]; o_sd = np.nanstd(od, ddof=1); o_n = len(od); o_ssd = np.mean([obs_sd[m] for m in ms])
        n_sd = np.array([np.nanstd([d for m in ms for d in c[m][0]], ddof=1) for c in nul]); n_n = np.array([sum(len(c[m][0]) for m in ms) for c in nul]); n_ssd = np.array([np.mean([c[m][1] for m in ms]) for c in nul])
        n_sd = n_sd[~np.isnan(n_sd)]
        add("S2", "Excursion size (SD of pre-to-post entropy change) / run-order shuffle", sub, sc, o_sd / n_sd.mean(), rankp(n_sd, o_sd), f"observed {o_sd:.1f} vs null {n_sd.mean():.1f} [{np.percentile(n_sd, 2.5):.1f}, {np.percentile(n_sd, 97.5):.1f}]", "run-order shuffle (200)", 1)
        add("S2", "Excursion frequency / run-order shuffle", sub, sc, o_n / n_n.mean(), rankp(n_n, o_n), f"observed {o_n} vs null {n_n.mean():.1f} [{np.percentile(n_n, 2.5):.0f}, {np.percentile(n_n, 97.5):.0f}]", "run-order shuffle (200)", 1)
        add("S2", "SD of the entropy series / run-order shuffle (regulation between excursions)", sub, sc, o_ssd / n_ssd.mean(), rankp(n_ssd, o_ssd, high=False), f"observed {o_ssd:.1f} vs null {n_ssd.mean():.1f}", "run-order shuffle (200)", 1)
    # fixed point relocation (eta2 by stage, 200 shuffles) and periodicity (10-min cut, 100 shuffles per segment)
    eta = {}; per = []
    for m in MIDS:
        st = D["state"][m]; x = LP.entropy_series(st, D["maxbits"][m]); sec = np.arange(x.size) + 30.0
        stl = CM.stage_of_seconds(m, sec); stl = np.where(stl == "pre", "none", stl).astype(object); o = eta2(x, stl)
        nn = np.array([eta2(LP.entropy_series(shuffled(st), D["maxbits"][m]), stl) for _ in range(200)]); eta[m] = (o, nn.mean())
        T = st.size / 2.0; W = 600
        for s0 in np.arange(0, T - W + 1, W / 2):
            seg = st[int(s0 * 2):int((s0 + W) * 2)]
            if len(np.unique(seg)) < 2: continue
            p, _ = periodic_p(seg, 1, W / 2); per.append((m, p))
    for sc, ms in SCOPES:
        d = np.array([eta[m][0] - eta[m][1] for m in ms]); add("S2", "Fixed point relocates across agenda stages (eta2 observed - run-shuffle)", sub, sc, d.mean(), wp(d), f"eta2 {np.mean([eta[m][0] for m in ms]):.3f} vs null {np.mean([eta[m][1] for m in ms]):.3f}", "run-order shuffle (200), Wilcoxon over meetings", 0)
        pv = np.array([p for m, p in per if m in ms and not np.isnan(p)]); add("S2", "Share of periodic 10-min segments (chance .05)", sub, sc, (pv < .05).mean(), np.nan, f"{int((pv < .05).sum())} of {pv.size} segments", "run-order shuffle (100 per segment)", .05)

# ---------------- Study 3: event-anchored statistics vs surrogate events
words = {}
for m in MIDS:
    tx = CM.transcript(m); Rl = CM.roles(m); r = tx.speaker_id.astype(str).map(lambda s: Rl.get(s, "OTHER")); w = tx.text.astype(str).str.split().str.len()
    for k_, v in w.groupby(r).sum().items(): words[(TEAM[m], k_)] = words.get((TEAM[m], k_), 0) + v
QUIET = {t: min([(v, k_) for (tt, k_), v in words.items() if tt == t and k_ not in ("FACILITATOR", "OTHER")])[1] for t in "AB"}
def initiator(m, t):
    g = TUm[m]; pre = g[(g.t >= t - 15) & (g.t < t)]; dom = pre.groupby("role").dur.sum().idxmax() if len(pre) else None
    win = g[(g.t >= t - 5) & (g.t <= t + 10)]; win = win[win.role != dom] if dom is not None else win
    return win.role.iloc[0] if len(win) else None
Z = {m: g.set_index("sec")[["topic_entropy_res", "ret_res", "sem_shift"]].pipe(lambda x: (x - x.mean()) / x.std()) for m, g in G.groupby("mid")}
STATS = ["agenda_coinc", "agenda_anticip", "member_q45", "floor_coinc", "open_question", "init_fac", "init_quiet", "pair_30_75", "topic_entropy_res", "ret_res", "sem_shift"]
NAMES = {"agenda_coinc": "Events coincide with agenda onsets (+/-30 s)", "agenda_anticip": "Events anticipate the next agenda stage (15-60 s before)", "member_q45": "Member questions in the 45 s after onset",
         "floor_coinc": "Events coincide with extended floor turns (+/-30 s)", "open_question": "Opening turn is a question", "init_fac": "Events initiated by the facilitator", "init_quiet": "Events initiated by the least-talkative member",
         "pair_30_75": "Inter-event intervals of 30-75 s (event pairing)", "topic_entropy_res": "Topic mixing at onset (z)", "ret_res": "Return to earlier subjects at onset (z)", "sem_shift": "Semantic shift at onset (z)"}
def stats_for(evs, ms):
    n = 0; s = dict.fromkeys(STATS, 0.0); c_open = 0; c_init = 0; c_pair = 0; cz = {k: [] for k in ["topic_entropy_res", "ret_res", "sem_shift"]}
    for m in ms:
        ev = np.sort(np.asarray(evs[m], float)); n += ev.size
        if ev.size == 0: continue
        ag = np.array(P[m]["agenda"]); g = TUm[m]; fl = np.array(P[m]["floor"])
        s["agenda_coinc"] += np.sum(near(ev, ag) <= 30) if ag.size else 0
        s["agenda_anticip"] += sum(np.any(((ag - t) >= 15) & ((ag - t) <= 60)) for t in ev) if ag.size else 0
        mq = g[g.question & (g.role != "FACILITATOR") & (g.role != "OTHER")].t.to_numpy(); s["member_q45"] += sum(np.sum((mq > t) & (mq <= t + 45)) for t in ev)
        s["floor_coinc"] += np.sum(near(ev, fl) <= 30) if fl.size else 0
        iv = np.diff(ev); s["pair_30_75"] += np.sum((iv >= 30) & (iv <= 75)); c_pair += iv.size
        for t in ev:
            o = g[(g.t >= t - 5) & (g.t <= t + 10)]
            if len(o): s["open_question"] += float(o.question.iloc[0]); c_open += 1
            ini = initiator(m, t)
            if ini is not None: s["init_fac"] += ini == "FACILITATOR"; s["init_quiet"] += ini == QUIET[TEAM[m]]; c_init += 1
            z = Z[m]; idx = z.index.to_numpy(); k = np.searchsorted(idx, t)
            if 0 <= k < idx.size and abs(idx[k] - t) <= 5:
                for c in cz:
                    if not np.isnan(z[c].iloc[k]): cz[c].append(z[c].iloc[k])
    for k in ["agenda_coinc", "agenda_anticip", "member_q45", "floor_coinc"]: s[k] /= max(n, 1)
    s["open_question"] /= max(c_open, 1); s["init_fac"] /= max(c_init, 1); s["init_quiet"] /= max(c_init, 1); s["pair_30_75"] /= max(c_pair, 1)
    for c in cz: s[c] = np.mean(cz[c])
    return s
for sub, D in SUB.items():
    if not D["has_sur"]: print("Study 3 event rows skipped for", sub, "(surrogate events incomplete)", flush=True); continue
    print("Study 3", sub, flush=True)
    for sc, ms in SCOPES:
        o = stats_for(D["events"], ms); sr = [stats_for({m: D["sur"][m][k] for m in ms}, ms) for k in range(20)]
        for k in STATS:
            v = np.array([x[k] for x in sr])
            if k in ("topic_entropy_res", "ret_res", "sem_shift"):
                d = o[k] - v.mean(); add("S3", NAMES[k], sub, sc, d, rankp(v, o[k], high=d >= 0), f"z observed {o[k]:+.2f} minus surrogate {v.mean():+.2f}", "surrogate events (20)", 0)
            else:
                r = o[k] / v.mean(); add("S3", NAMES[k], sub, sc, r, rankp(v, o[k], high=r >= 1), f"observed {o[k]:.3f} / surrogate {v.mean():.3f}", "surrogate events (20)", 1)
# centralization (Poisson, meeting fixed effects) and review vs IDS interior rates
for sub, D in SUB.items():
    print("Study 3 blocks and stages", sub, flush=True)
    B = B4.copy(); B["team"] = B.mid.map(TEAM); B["ev"] = [int(np.sum((D["events"][m] >= s0) & (D["events"][m] < s0 + 300))) for m, s0 in zip(B.mid, B.s0)]
    B["cz"] = B.groupby("mid").central.transform(lambda x: (x - x.mean()) / x.std()); B["ids"] = (B.stage == "ids").astype(int); B = B.dropna(subset=["cz"])
    for sc, ms in SCOPES:
        f = smf.glm("ev ~ cz + ids + mid", data=B[B.mid.isin(ms)], family=sm.families.Poisson()).fit()
        add("S3", "Centralized 5-min blocks have fewer events (rate ratio per SD)", sub, sc, np.exp(f.params["cz"]), f.pvalues["cz"], "rate ratio", "Poisson, meeting fixed effects", 1)
    # original Study 6 rule (l10_analysis.py): share of stage seconds with RMSE above the event threshold, whole stages,
    # per meeting weighted by stage duration; review = scorecard + rock_review + todo
    rv = {}; ids = {}
    for m in MIDS:
        mt = D["metrics"][m]; sec = mt.second.to_numpy(float); rm = mt.rmse_g.to_numpy(float); peak = rm > np.nanmean(rm) + 2.33 * np.nanstd(rm)
        tr = tI = 0.0; nr = nI = 0
        for name, s0, s1 in CM.stage_segments(m):
            k = (sec >= s0) & (sec < s1)
            if k.sum() < 3: continue
            if name in CM.REVIEW: tr += k.sum(); nr += peak[k].sum()
            elif name == "ids": tI += k.sum(); nI += peak[k].sum()
        if tr > 0 and tI > 0: rv[m] = 100 * nr / tr; ids[m] = 100 * nI / tI
    for sc, ms in SCOPES:
        mm = [m for m in ms if m in rv]; d = np.array([rv[m] - ids[m] for m in mm])
        add("S3", "Review stages spend more time above the reorganization threshold than IDS (% of stage time, difference)", sub, sc, d.mean(), wp(d), f"review {np.mean([rv[m] for m in mm]):.2f}% vs IDS {np.mean([ids[m] for m in mm]):.2f}%, n = {len(mm)}", "Wilcoxon over meetings", 0)
# rise of %DET variance before events (observed; all vs isolated)
for sub, D in SUB.items():
    print("Study 3 precursor", sub, flush=True)
    res = {}
    for m in MIDS:
        mt = D["metrics"][m]; secs = mt.second.to_numpy(float); det = mt.det_g.to_numpy(float); ev = np.asarray(D["events"][m], float); r = {}
        for iso in (False, True):
            te, tb, n_ = CT.contrast(secs, det, ev, iso); r["iso" if iso else "all"] = te - tb if n_ else np.nan
        res[m] = r
    for sc, ms in SCOPES:
        for k, lab in [("all", "all events"), ("iso", "isolated events, none in the previous 4 min")]:
            d = np.array([res[m][k] for m in ms]); add("S3", f"Rise of %DET variance before onset, {lab} (Kendall tau, event - baseline)", sub, sc, np.nanmean(d), wp(d), "mean over meetings", "matched baselines; Wilcoxon over meetings", 0)

# ---------------- Study 4
PAN = {}
for sub, D in SUB.items():
    rws = []
    for m in MIDS:
        mt = D["metrics"][m]; rws.append(dict(mid=m, team=TEAM[m], week=Wk[m], entropy=mt.entropy_g.mean(), det=mt.det_g.mean(), event_rate=len(D["events"][m]) / (P[m]["T"] / 3600)))
    PAN[sub] = pd.DataFrame(rws).sort_values(["team", "week"]).reset_index(drop=True)
MEAS = ["event_rate", "entropy", "det"]; LAB = {"event_rate": "Reorganization events per hour", "entropy": "Mean %MaxEnt", "det": "Mean %DET"}
for sub, Dp in PAN.items():
    print("Study 4", sub, flush=True)
    for v in MEAS:
        for t, g in Dp.groupby("team"):
            tau, p = kendalltau(g.week, g[v]); add("S4", f"Trend over weeks: {LAB[v]} (Kendall tau)", sub, t, tau, p, "Kendall tau with week", "—", 0)
    lag = lambda xs: np.mean([spearmanr(x[:-1], x[1:])[0] for x in xs])
    for v in ["det", "entropy"]:
        xs = [g[v].to_numpy(float) for _, g in Dp.groupby("team")]; o = lag(xs); null = np.array([lag([rng.permutation(x) for x in xs]) for _ in range(5000)])
        add("S4", f"Consecutive meetings alternate: lag-1 Spearman rho of {LAB[v]}", sub, "pooled", o, (np.sum(np.abs(null) >= abs(o)) + 1) / 5001, "mean of the two teams", "order permutation within team (5,000), two-sided", 0)
        for t, g in Dp.groupby("team"):
            x = g[v].to_numpy(float); r_, p_ = spearmanr(x[:-1], x[1:]); add("S4", f"Consecutive meetings alternate: lag-1 Spearman rho of {LAB[v]}", sub, t, r_, p_, "Spearman rho", "—", 0)
    # midpoint step at k = 10 beyond the linear trend; residual permutation within team (2,000), global mean F
    def stepF(d, v):
        f = smf.ols(f"{v} ~ C(team) * week + after", data=d).fit(); return f.tvalues["after"] ** 2, f.params["after"] / d[v].std()
    d0 = Dp.assign(after=(Dp.week > 10).astype(int)); Fo = {}; So = {}; base = {}
    for v in MEAS:
        Fo[v], So[v] = stepF(d0, v); fb = smf.ols(f"{v} ~ C(team) * week", data=d0).fit(); base[v] = (fb.fittedvalues.to_numpy(), fb.resid.to_numpy())
    NP = 2000; Fn = {v: np.zeros(NP) for v in MEAS}
    for k in range(NP):
        perm = np.concatenate([rng.permutation(np.flatnonzero(d0.team.to_numpy() == t)) for t in "AB"]); dk = d0.copy()
        for v in MEAS: fit, res = base[v]; dk[v] = fit + res[perm]
        for v in MEAS: Fn[v][k] = stepF(dk, v)[0]
    for v in MEAS: add("S4", f"Midpoint step after meeting 10 beyond the linear trend: {LAB[v]} (step in SD)", sub, "pooled", So[v], rankp(Fn[v], Fo[v]), "step / SD of the measure", "residual permutation within team (2,000)", 0)
    gF = np.mean([Fo[v] for v in MEAS]); gN = np.mean([Fn[v] for v in MEAS], 0); add("S4", "Midpoint step, global test over the three turn-taking measures (mean F)", sub, "pooled", gF, rankp(gN, gF), "mean F", "residual permutation within team (2,000)", 0)

# ---------------- output
T_ = pd.DataFrame(rows); T_.to_csv(f"{LP.RES}/lshpure_replication.csv", index=False)
L = ["HEADLINE STATISTICS UNDER THE TWO SUBSTRATES (LSH-WD = manuscript; pure LSH = last speaker holds until the next onset)",
     "value (p) for pooled | Team A | Team B; 'same' = same direction relative to the reference value in every scope available in both substrates", ""]
for (sec, h), g in T_.groupby(["section", "headline"], sort=False):
    L.append(f"[{sec}] {h}")
    dirs = {}
    for sub in SUB:
        gs = g[g.substrate == sub]
        if gs.empty: L.append(f"    {sub:<8} (not computed)"); continue
        cells = []
        for sc in ["pooled", "A", "B"]:
            r = gs[gs.scope == sc]
            if r.empty: continue
            r = r.iloc[0]; cells.append(f"{sc} {r.value:+.3f}" + (f" (p={r.p:.3f})" if pd.notna(r.p) else "")); dirs.setdefault(sc, {})[sub] = np.sign(r.value - r.ref)
        L.append(f"    {sub:<8} " + " | ".join(cells) + f"   [{gs.iloc[0].unit}; {gs.iloc[0].null}]")
    same = all(len(set(d.values())) == 1 for d in dirs.values() if len(d) == 2)
    L.append(f"    same direction: {'yes' if same else 'NO'}"); L.append("")
open(f"{LP.RES}/lshpure_replication_summary.txt", "w").write("\n".join(L)); print("\n".join(L))
