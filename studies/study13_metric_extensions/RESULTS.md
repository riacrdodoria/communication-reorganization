# Study 13 — Metric extensions — results

All numbers from the scripts in this folder (2026-10-30), 34 meetings (17 per team), 913 events.
Wilcoxon tests are across meetings on within-meeting differences; permutation p = (b + 1)/(N + 1).
Run-shuffle null = the order of team-state runs is permuted (state totals and run lengths kept).

## 1. Run-shuffle check of Study 2's excursion amplitude (`runshuffle_study1.py`, 200 surrogate corpora)
| Quantity | Observed | Run-shuffle mean [95 %] | p (null ≥ obs) | Ratio |
|---|---|---|---|---|
| SD of pre-to-post entropy excursion at peaks | 14.82 | 12.94 [9.72, 16.56] | .169 | 1.15 |
| Number of entropy peaks (mean + 2 SD, 60-s separation) | 49 | 25.4 | .005 | 1.93 |
| Mean SD of the entropy series | 17.41 | 18.25 | — | 0.95 |

The amplitude that exceeded AR(1)/VAR(1) surrogates (Study 2) is reproduced by the turn-length mix. The
temporal organization lies in excursion frequency and in a slightly more regulated series.

## 2. Gorman–Wiltshire system type
**Between meetings (`typology.py`).** Periodicity (1–5 min) tested in each third of the meeting against
200 run-shuffles: 33/34 meetings System I (no periodic third), 1/34 System III (one periodic third,
period 2.4 min). Entropy SD relative to surrogates: mean ratio 0.95 (0.85–1.07).

**Within meetings, by cut (`system_within.py`, `system_cuts.py`).**
| Cut | Segments | Periodic share (p < .05) | Expected by chance |
|---|---|---|---|
| Fixed 5 min (step 2.5) | 1200 | .030 | .05 |
| Fixed 10 min (step 5) | 574 | .026 | .05 |
| Fixed 20 min (step 10) | 259 | .012 | .05 |
| L10 stage ≥ 8 min | 82 | .000 | .05 |

No cut yields periodicity above chance: within meetings the regime is System I throughout.
Periodic (II/III) and non-periodic 10-min segments do not differ in event count (+0.08, p = .84, n = 8).

**Does the fixed point move?** Share of %MaxEnt variance between segments (eta²), observed vs the same
partition applied to 200 run-shuffled versions of the meeting.
| Partition | eta² observed | eta² null | Meetings p < .05 | Wilcoxon p |
|---|---|---|---|---|
| L10 agenda stages | .097 | .055 | 11/34 | 4.3e-4 |
| Topic episodes | .368 | .281 | 15/34 | 8.8e-7 |

**Blind segmentation (PELT, L2 cost, min size 60 s).** Default penalty: 38.8 change points per meeting
vs 40.1 in run-shuffled meetings (p = .023; median regime 1.8 min). Distance to the nearest boundary vs
1000 circular shifts:
| Penalty | Change points / meeting | Stage boundary: obs vs null (s) | p | Topic boundary: obs vs null (s) | p |
|---|---|---|---|---|---|
| ×1 | 38.8 | 640 vs 633 | .52 | 76 vs 77 | .59 |
| ×5 | 10.9 | 566 vs 630 | .05 | 80 vs 77 | .33 |
| ×20 | 2.0 | 603 vs 657 | .54 | 68 vs 79 | .27 |

## 3. Critical slowing down before events (`csd.py`, `csd_gap.py`)
Pre-event window of 150 s, Gaussian detrending (bandwidth 30 s), rolling variance and lag-5
autocorrelation in 40-s windows; indicator = Kendall τ over time; 3 matched baselines per event (≥ 90 s
from any event). The metric windows are centred (60 s), so a window ending at onset contains up to 30 s
of post-onset data; the 30-s gap version is the leakage-free result.
| Gap before onset | %DET variance: meetings ev > base | p | %DET lag-5 AC: meetings ev > base | p |
|---|---|---|---|---|
| 0 s (leaks post-onset data) | 34/34 | < .0001 | 26/34 | .0005 |
| **30 s** | **32/34** | **< .0001** | **25/34** | **.0004** |
| 60 s | 23/34 | .022 | 22/34 | .041 |

With a 30-s gap, by trigger class (variance): TRANSITION 29/34 (p < .0001), INTERIOR_HANDOFF 25/34
(p = .003), INTERIOR_OTHER 24/34 (p = .025). %MaxEnt shows no variance rise at any gap.

## 4. Event rhythm (`rhythm.py`)
- Burstiness of event onsets B = .071 vs −.036 under a uniform null (Wilcoxon p = 6.2e-8; 10/34 meetings
  individually p < .05); memory M = −.047 (n.s.). Utterance onsets: B = .073, M = +.136.
- Allan factor (observed vs null): 30 s 0.88 vs 1.00 (p = 3.7e-7); 60 s 0.90 vs 1.00 (p = .001); 120 s
  1.01 vs 1.01; 300 s 1.19 vs 1.02 (p = .10); 600 s 1.28 vs 1.07 (p = .018). Events are refractory at
  30–60 s and cluster at the 10-min scale.

## 5. Routinization across weeks (`routinization.py`; Kendall τ with week, 17 meetings per team) — see §11 before using
| Measure | Team A τ (p) | Team B τ (p) |
|---|---|---|
| Markov entropy rate of speaker transitions | −.54 (.002) | −.38 (.034) |
| Member-to-member transition share | −.38 (.034) | −.59 (.001) |
| Distance to previous meeting's transition matrix | +.15 (.45) | +.10 (.63) |
| Multiscale-entropy complexity index (`multiscale.py`) | −.47 (.01) | −.12 (.54) |

## 6. Turn allocation (`rem.py`; conditional logit, 16,298 choice sets, 45,960 candidate rows) — near-event rows retracted, see §11
| Term | M1 OR (p) | Interaction with near-event (±30 s) | with IDS | with week (z) |
|---|---|---|---|---|
| Reciprocity (candidate held turn t−1) | 1.48 (1e-51) | ×0.86 (.004) | ×0.89 (.036) | ×0.95 (.065) |
| Recency (log s since last turn) | 0.61 (1e-195) | ×0.97 (.36) | ×0.89 (6e-4) | ×0.94 (7e-4) |
| Participation share so far | 11.9 (5e-87) | ×0.93 (.77) | ×4.24 (1e-8) | ×0.89 (.36) |
| Facilitator role | 1.18 (2e-10) | ×0.86 (.006) | ×1.13 (.021) | ×1.06 (.038) |

Interactions from the joint model M5 (AIC 24,108.5 vs 24,238.0 for M1; refitted 2026-10-30 with up to 3,000
BFGS iterations after one fit had not converged; changes are in the third decimal). Team-specific week trends:
reciprocity × week Team A −.018 (p = .56), Team B +.046 (p = .044); facilitator × week Team A +.045
(p = .27), Team B +.089 (p = .003).

## 7. Metric battery (`battery.py`; 60-s windows, step 5 s)
PCA on within-meeting z-scores: PC1 67 %, PC2 10 %, PC3 9 % (PC3 is silence share). Standardized
contrast d, events (±15 s vs ≥ 90 s) and topic boundaries (±15 s vs ≥ 60 s from a boundary); all
p < .0001 except silence.
| Metric | d event | d boundary | | Metric | d event | d boundary |
|---|---|---|---|---|---|---|
| %MaxEnt | +0.94 | +0.86 | | LZ76 | +0.99 | +0.79 |
| %DET | −1.13 | −0.88 | | Conditional entropy | +1.18 | +0.99 |
| RR | −0.86 | −0.80 | | Switch rate | +1.16 | +1.01 |
| LAM | −0.89 | −0.75 | | Active speakers | +0.74 | +0.75 |
| TT | −0.91 | −0.85 | | Top-speaker share | −0.69 | −0.63 |
| Silence share | +0.34 (p = .0001) | +0.19 (p = .005) | | | | |

## 8. Multiscale (`multiscale.py`)
| Window | Event d | Boundary d | Review − IDS d |
|---|---|---|---|
| 15 s | +0.74 | +0.75 | +0.11 (p = .011) |
| 30 s | +0.88 | +0.86 | +0.16 (p = .007) |
| 60 s | +0.94 | +0.86 | +0.25 (p = .001) |
| 120 s | +0.87 | +0.83 | +0.39 (p = 4e-4) |
| 240 s | +0.70 | +0.70 | +0.57 (p = 7e-5) |

DFA α of speaker switches 0.741 vs run-shuffled 0.736 (p = .12); of %MaxEnt (15 s) 1.120 vs 1.112
(p = .05). Multiscale sample entropy complexity index 11.22 vs 10.90 (p = 4.6e-4), the excess confined
to scales ≤ 22 s.

## 9. State space grid (`ssg.py`)
Axes: active speakers × top-speaker share (5 bins). The modal cell moves from "2 speakers, top share
≥ .85" at baseline and in IDS to "3 speakers, top share .40–.55" near events and in review stages
(same attractor near events and at baseline in only 2/34 meetings). Cells per 10 min and visit duration
depend on segment length (near-event and review segments are short) and are not interpreted.

## 10. Label-free content (`content.py`; TF-IDF, KMeans k ≤ 12, controls: log word counts, speakers)
| Measure | Events d (n positive) | p | Topic boundaries d (n positive) | p |
|---|---|---|---|---|
| Topic entropy (raw) | +0.69 (34/34) | 1e-10 | +0.62 (34/34) | 1e-10 |
| Topic entropy (residual) | +0.35 (33/34) | 8e-10 | +0.26 (34/34) | 1e-10 |
| Lexical novelty (raw) | −0.16 (10/34) | .005 | −0.11 (11/34) | .020 |
| Lexical novelty (residual) | −0.16 (9/34) | .001 | −0.06 (12/34) | .18 |

Lead–lag around event onset (standardized residuals): topic entropy rises from −40 s, peaks at 0 to
+10 s (+0.27), returns by +40 s; novelty is lowest at −20 s (−0.12) and turns positive after +50 s.
Cross-speaker lexical uptake .077 vs .025 for far-apart turn pairs (ratio 3.26, p = 1e-10);
self-continuation .084 (above cross-speaker, p = .003); uptake near events .078 vs baseline .075 (p = .55).
Mean novelty rises with week in Team B (τ = +.43, p = .017; Team A +.31, p = .09).

## 11. Artifact checks (`rem_artifacts.py`, `routinization_artifacts.py`)
**Turn allocation near events.** Controls: interactions of every base term with local %MaxEnt (z within meeting) and
with the number of distinct speakers in the previous 60 s. Placebo: entropy peaks above the meeting's 90th percentile
that are ≥ 90 s from any event.
| Model | reciprocity × near OR (p) | facilitator × near OR (p) |
|---|---|---|
| Near-event terms only | 0.866 (.007) | 0.862 (.006) |
| + local-entropy controls | 0.998 (.98) | 0.962 (.49) |
| Placebo peaks only | 0.851 (.065) | 0.819 (.026) |
| Circular-shift null, controlled model (100 shifts) | p = .59 | p = .27 |
Local entropy itself carries the effect (reciprocity × entropy OR .745, facilitator × entropy OR .785, both p < 1e-9).
The near-event moderation is therefore not event-specific.

**Routinization.** Decomposition: H_ind = entropy rate expected from turn shares alone; S = H_ind − H_obs.
| Kendall τ with week | Team A | Team B |
|---|---|---|
| H_obs, all meetings | −.54 (.002) | −.38 (.034) |
| H_obs, three members present | −.44 (.042) | −.47 (.016) |
| H_obs, before the transcription-tool change (weeks 1–12) | −.09 (.74) | −.52 (.021) |
| S (structure beyond shares) | +.00 (1.0) | +.38 (.034) |
| Facilitator turn share | +.37 (.042) | +.57 (.001) |
| Member-to-member excess over shares | −.12 (.54) | −.47 (.008) |
Pooled OLS with absence and tool covariates: week b = −.013 (p = .135); absence b = −.32 (p < .001); tool n.s.
Meetings with a member absent have the lowest entropy rates (0.86 vs 1.27).

## 12. Change-point anatomy (`cp_anatomy.py`; 1,318 PELT change points)
| Property | Observed | Null | p |
|---|---|---|---|
| Mean absolute level shift (%MaxEnt), vs change points of 20 run-shuffles per meeting | 26.2 | 29.3 | 3.5e-10 |
| Change points beyond the shuffle's 95th percentile | 1.7 % | 5 % | — |
| Within 15 s of a long-turn (≥ 30 s) start or end, vs circular shift | .543 | .415 | 3.6e-8 |
| Dominant floor holder differs before vs after (60 s) | .485 | .432 | 1.7e-5 |
| Mean distance to nearest event (s) | 128 | 132 | .046 |
| Strong change points (n = 22): distance to nearest event (s) | 52 | 127 | .004 |
Stage distribution of change points equals the stage distribution of meeting time (IDS 61 %). The facilitator
dominates the minute after a downward shift in 52 % of cases vs 49 % of random minutes. Content within ±15 s:
residual novelty +0.14 (p = .001), residual topic entropy −0.17 (p = 3e-5); long-turn boundaries without a change
point show the same direction (+0.18, −0.15), so the content signature belongs to extended floor turns generally.

## 13. Divisions of meeting time (`partitions.py`; 34 meetings, 1,000 circular shifts)
| Division | Boundaries | Per hour | Median segment |
|---|---|---|---|
| Agenda (L10 stage) | 165 | 3.2 | 6.4 min |
| Topic episode | 936 | 17.9 | 2.6 min |
| Reorganization event | 913 | 17.5 | 1.8 min |
| Entropy level shift (PELT) | 1,318 | 25.4 | 1.8 min |
| Extended floor turn (≥ 30 s) | 1,543 | 29.8 | 1.6 min |
| Lexical novelty peak | 842 | 16.2 | 2.2 min |

Observed / expected share of reference boundaries with a target boundary within ±30 s (* enrichment p < .01,
° depletion p < .01):
| ref \ target | agenda | topic | event | level | floor | novelty |
|---|---|---|---|---|---|---|
| agenda | — | 1.55* | 1.49* | 1.01 | 1.02 | 1.01 |
| topic | 1.56* | — | 1.62* | 1.00 | 0.80° | 1.04 |
| event | 1.49* | 1.59* | — | 1.07 | 0.80° | 1.03 |
| level | 1.01 | 1.02 | 1.12* | — | 1.16* | 1.15* |
| floor | 0.99 | 0.78° | 0.85° | 1.19* | — | 1.09* |
| novelty | 1.09 | 1.04 | 1.03 | 1.16* | 1.14* | — |
The same two-family pattern holds at ±15 s and ±60 s (`results/partitions_summary.txt`). Figure:
`paper_figures/fig_partitions.png`.

## 14. Floor states and the two clocks (`floor_cycle.py`)
Floor state every 5 s (60-s windows): F1 = top-speaker share ≥ .70 (46 % of time); F2 = ≥ 3 active speakers and top
share < .50 (19 %); MIX otherwise (36 %). Median dwell: F1 45 s, F2 20 s, MIX 20 s.

**Boundaries by floor state** (observed / expected from 300 circular shifts; all listed ratios p < .01 except where n.s.):
| Boundary | n | F1 | MIX | F2 |
|---|---|---|---|---|
| Agenda stage | 165 | 0.58 | 1.20 | 1.58 |
| Topic | 936 | 0.59 | 1.13 | 1.63 |
| Reorganization event | 913 | 0.47 | 1.31 | 1.68 |
| Entropy level shift | 1,318 | 1.36 | 0.83 | 0.44 |
| Extended floor turn onset | 1,543 | 1.03 (n.s.) | 1.23 | 0.42 |
| Lexical novelty peak | 842 | 1.03 (n.s.) | 0.98 (n.s.) | 0.98 (n.s.) |

Content by state (mean of meeting means): residual topic entropy F1 −.025, MIX +.025, F2 +.003 (F1 vs F2 p = 3.5e-5);
residual novelty F1 +.004, F2 −.002 (p = .06).

**Long turns.** 1,543 turns ≥ 30 s; an event within [−10, +60] s of the turn end in 28.8 % (circular-shift expectation
28.4 %, ratio 1.01, p = .35; 10–30 s turns 34.9 %). Logit with meeting fixed effects: residual novelty OR .85 (p = .036),
log duration OR .76 (p = .052), facilitator OR .85 (p = .21). Lexical uptake of the long turn by other speakers in the
next 120 s exceeds a far-turn null by +.025 (p = 1.3e-8); OLS with meeting fixed effects: event follows b = +.0105
(p = .030), facilitator turn b = −.013 (p = .005), novelty n.s. Caveat: others talk more after events, which can raise
uptake. Events preceded by a long-turn end (53 % of events) do not differ in topic entropy or novelty from other events.

**Two origins of topics** (936 topics: opened by a long turn only 22.6 %, by an event only 28.7 %, both 13.2 %,
neither 35.4 %). Individual vs collective, within-meeting Wilcoxon (34 meetings): duration 4.16 vs 2.40 min (p < .001);
mean entropy 34.2 vs 48.0 %MaxEnt (p < .001); events per minute .31 vs .40 (p = .19); novelty in the first minute
.019 vs .004 (p = .07); facilitator as opener .35 vs .31 (p = .33). Review stages have more collectively opened topics
(34 %) than IDS (27 %).

**Centralization** (570 five-minute blocks, Poisson GLM with meeting fixed effects, IDS indicator): collective
boundaries (events + topics) RR .861 per SD of degree centralization in the same block (p < .001) and RR .949 in the
next block controlling for the current count (p = .048); individual boundaries (long turns + level shifts) RR 1.03
(p = .21) and 1.01 (p = .65).

**By stage** (±30 s, 500 circular shifts): topic→event 1.76 (review) and 1.47 (IDS); event→floor 0.69 and 0.78;
topic→floor 0.66 and 0.82 (all p = .002); level→floor 1.08 (n.s.) and 1.16 (p = .002); novelty→level 1.22 and 1.12
(p ≤ .012). Figure: `paper_figures/fig_partitions.png`, panel D.

## 15. Topic triangulation (`topic_triangulation.py`, `topic_llm_check.py`)
Segmentations: EMB (sentence embeddings, paraphrase-multilingual-MiniLM-L12-v2), NETC (Louvain communities of the
meeting's lemma co-occurrence network; 406 lemmas, 7.0 communities, modularity .22 on average), NETG (weighted Jaccard
between the semantic networks of the minute before and after), TILE (original lexical tiling), AGENDA, and LLM topics
(8 meetings). Time-based TextTiling depth, boundaries above mean + 0.5 SD, ≥ 60 s apart. Text-shuffle null: texts
permuted across utterances within word-count quintiles (20 per meeting).

| Segmentation | Per hour (shuffled) | Marker ±15 s (shuffled) | Pause ±15 s | F2 ratio (shuffled, 95 %) | → event (shuffled) | → floor turn (shuffled) |
|---|---|---|---|---|---|---|
| EMB | 27.3 (28.7) | 1.06 n.s. (1.00) | 1.14 | 1.00 (0.82 [0.76, 0.89]) | 1.02 n.s. (0.92) | 1.15 (1.15) |
| NETC | 27.7 (30.1) | 1.17 (1.01) | 1.13 | 1.08 (0.91 [0.86, 0.98]) | 1.06 (0.97) | 1.08 (1.11) |
| NETG | 23.5 (23.9) | 1.16 (1.04) | 1.13 | 1.03 (1.05 [0.95, 1.17]) | 1.06 (1.12) | 1.02 (1.02) |
| TILE | 17.9 (17.9) | 1.46 (1.38) | 1.44 | 1.65 (1.61 [1.55, 1.72]) | 1.62 (1.52) | 0.81 (0.83) |
| AGENDA | 3.2 | 2.37 | 1.46 | 1.63 | 1.49 | 1.03 |
| LLM (8 meetings) | 5.2 | — | — | 1.36 (F1 0.54) | 1.35 (p = .05) | 1.04 |

Agreement (±30 s): EMB–NETC 1.33, EMB–NETG 1.42, NETC–NETG 1.38, semantic–TILE 1.14–1.19, semantic–AGENDA 1.05–1.18
(n.s.), TILE–AGENDA 1.57, LLM–AGENDA 2.51, LLM–semantic 0.96–1.11 (n.s.).
Continuous semantic shift (z within meeting): at agenda boundaries EMB +.14 (p = .033), NETC +.16 (p = .012), NETG
+.27 (p = 6.5e-6); at events EMB −.16 (p = 9e-4), NETC +.05 n.s., NETG −.06 n.s.; by floor state EMB F1 +.12, MIX −.03,
F2 −.18 (F2 − F1 p = 2.5e-6), NETG F1 +.03, F2 −.07 (p = .009).
Utterance embeddings and lemmas are computed locally (`topic_semantics_cache.py`) and not distributed.

## 16. LLM topic segmentation of all 34 meetings (`llm_topics_analysis.py`, protocol `llm_topics_PROTOCOL.md`)
One agent per meeting, identical instructions, input = row number and utterance text only. 525 topic boundaries
(10.1 per hour, median topic 3.6 min) and 1,144 subtopic boundaries (22.0 per hour). Topic kinds: report 34.7 %,
problem 31.1 %, procedural 16.5 %, decision 9.8 %, social 6.6 %. Test-retest against the earlier 8-meeting LLM
segmentation: 49 % of earlier boundaries found within ±30 s (3.1× chance).

| Measure (±30 s unless noted; observed / circular expectation) | Topics | Subtopics |
|---|---|---|
| Agenda | 5.15 | 0.76 n.s. |
| Lexical tiling | 1.59 | 1.28 |
| Embeddings / semantic communities / network change | 1.27 / 1.27 / 1.18 | 1.16 / 1.07 / 1.13 |
| Topic-transition marker (±15 s) | 1.91 | 1.28 |
| Long pause (±15 s) | 1.51 | 1.25 |
| Embedding semantic shift, d (±15 s vs ≥ 60 s) | +0.39 (p = 8e-10) | +0.05 n.s. |
| Floor state F1 / MIX / F2 | 0.53 / 1.34 / 1.47 | 0.63 / 1.26 / 1.38 |
| Reorganization events | 1.48 | 1.23 |
| Extended floor turn | 1.03 n.s. | 1.05 n.s. |
All listed ratios p < .01 unless marked. By kind of the new topic, events: report 1.55, decision 1.57, procedural
1.50 (p ≤ .02), problem 1.24 (p = .06); decision and procedural topics start away from extended floor turns (0.58,
0.61; p ≤ .01). High-confidence topic boundaries 1.61× with events. Of reorganization events (mean over meetings),
24.8 % fall within ±30 s of an LLM topic boundary, 7.6 % of an agenda boundary, 25.5 % of either, and 36.5 % only of
a subtopic boundary.

## 17. Sequence dynamics, content dynamics II and moment atlas
Full outputs: `results/seqdyn_summary.txt`, `results/content2_summary.txt`, `results/atlas_summary.txt`; event-rate curves in `results/seqdyn_intensity.csv`; the 90-moment stratified sample in `results/atlas_sample.csv`.

```
A1. PARTICIPATION SHIFTS IN THE 2 MIN BEFORE EVENTS ([-150, -30] s) vs ENTROPY-MATCHED BASELINES (meeting means; Wilcoxon)
  ret       pre-event 0.687 vs baseline 0.688  diff -0.001  meetings + 17/34  p=0.866
  broaden   pre-event 0.312 vs baseline 0.312  diff -0.000  meetings + 17/34  p=0.946
  reentry   pre-event 0.062 vs baseline 0.069  diff -0.007  meetings + 16/34  p=0.343
  fac_in    pre-event 0.365 vs baseline 0.370  diff -0.005  meetings + 15/34  p=0.499
  m2m       pre-event 0.264 vs baseline 0.265  diff -0.001  meetings + 19/34  p=0.987
  question  pre-event 0.389 vs baseline 0.412  diff -0.023  meetings + 13/34  p=0.031
A2. THE TURN THAT OPENS AN EVENT vs 5 ENTROPY-MATCHED TURNS >= 90 s FROM EVENTS
  ret       opening 0.639 vs matched 0.644  p=0.775
  broaden   opening 0.361 vs matched 0.351  p=0.964
  reentry   opening 0.070 vs matched 0.073  p=0.376
  fac_in    opening 0.343 vs matched 0.364  p=0.201
  m2m       opening 0.277 vs matched 0.290  p=0.662
  question  opening 0.321 vs matched 0.395  p=0.001
  dur       opening 9.615 vs matched 13.149  p=0.000
B1. EVENT RATE AFTER EACH TRIGGER (observed / meeting rate; 95 % circular-shift band); lags in s
  event                      -120:1.19 -105:1.02 -90:1.08 -75:1.65+ -60:1.75+ -45:1.72+ -30:1.17 -15:0.26- +0:0.22- +15:1.13 +30:1.70+ +45:1.83+ +60:1.59+ +75:1.08 +90:1.04 +105:1.21 +120:0.94 +135:1.16 +150:1.20 +165:0.95 +180:1.21 +195:1.04 +210:1.09 +225:0.98 +240:1.08 +255:1.02 +270:1.12
  agenda                     -120:1.42 -105:1.34 -90:0.84 -75:1.42 -60:1.84+ -45:1.17 -30:2.09+ -15:1.74+ +0:0.99 +15:0.91 +30:1.34 +45:1.35 +60:0.94 +75:1.21 +90:1.23 +105:0.72 +120:1.11 +135:0.75 +150:1.04 +165:0.87 +180:1.36 +195:1.08 +210:1.08 +225:1.18 +240:0.98 +255:0.90 +270:0.70
  long-turn end              -120:1.05 -105:1.00 -90:0.69- -75:0.83- -60:0.63- -45:0.30- -30:0.58- -15:0.77- +0:1.06 +15:0.93 +30:0.92 +45:1.15 +60:1.01 +75:1.04 +90:1.02 +105:0.97 +120:0.95 +135:0.92 +150:0.99 +165:0.89 +180:1.04 +195:1.07 +210:1.09 +225:0.80- +240:0.99 +255:1.00 +270:1.08
  question (facilitator)     -120:1.07 -105:1.05 -90:0.97 -75:1.02 -60:1.13 -45:1.14+ -30:1.42+ -15:1.30+ +0:1.01 +15:1.17+ +30:1.17+ +45:1.00 +60:1.13 +75:1.04 +90:0.96 +105:1.06 +120:0.92 +135:0.92 +150:1.01 +165:0.98 +180:0.97 +195:1.00 +210:0.95 +225:0.98 +240:1.03 +255:0.95 +270:1.15+
  question (member)          -120:0.97 -105:1.13+ -90:1.11 -75:1.07 -60:1.23+ -45:1.23+ -30:1.65+ -15:1.49+ +0:1.19+ +15:1.40+ +30:1.16+ +45:1.05 +60:1.02 +75:1.09 +90:1.08 +105:1.04 +120:1.07 +135:1.12 +150:0.97 +165:0.98 +180:1.11 +195:1.12 +210:0.91 +225:0.91 +240:1.02 +255:1.03 +270:1.09
  re-entry (>=120 s silent)  -120:0.81 -105:0.58- -90:0.62- -75:0.77- -60:0.63- -45:0.92 -30:1.19 -15:1.33+ +0:1.21 +15:1.45+ +30:1.14 +45:1.17 +60:0.85 +75:1.11 +90:1.20 +105:1.06 +120:0.78 +135:1.13 +150:1.21 +165:1.22+ +180:0.90 +195:1.08 +210:1.00 +225:0.91 +240:0.79 +255:1.04 +270:1.31+
B2. HAWKES (gamma kernels, meeting baselines)
  Poisson AIC 11582.4 | self-excitation only AIC 11501.0 | self + agenda AIC 11498.5
  branching ratio (share of events triggered by earlier events) 0.191; self kernel mode 49 s, mean 54 s
  agenda excitation: events per agenda onset 0.077; kernel mode 201 s, mean 202 s

C. CONTENT RECURRENCE
  return to an earlier subject (>= 10 min before, same meeting)
    at events d=+0.127 (p=1.8e-02); 2 min before events d=+0.024 (p=8.7e-01); F1 -0.122 vs F2 +0.083 (p=8.9e-05)
  recurrence from earlier weeks (same team minus other team)
    at events d=-0.045 (p=3.4e-01); 2 min before events d=+0.056 (p=2.5e-01); F1 +0.034 vs F2 -0.104 (p=8.8e-03)
  team A: mean cross-week recurrence +0.0086 (> 0 means own past dominates; p=1.5e-04); trend over weeks tau=+0.15 p=0.450
  team B: mean cross-week recurrence +0.0194 (> 0 means own past dominates; p=3.1e-05); trend over weeks tau=-0.50 p=0.006
  event rate (per 10 min) by cross-week recurrence tercile: low 3.07, mid 3.58, high 3.01 (high - low p=0.789)

D. VOCABULARY DIFFUSION (lemmas new to the team after week 2, >= 5 uses)
  team A: 470 new lemmas; adopted by another role later 0.90
    A1           introduces 0.34 of new lemmas (word share 0.28, lift 1.19); adoption 0.91
    A2           introduces 0.15 of new lemmas (word share 0.18, lift 0.84); adoption 0.96
    A3           introduces 0.10 of new lemmas (word share 0.08, lift 1.26); adoption 1.00
    FACILITATOR  introduces 0.42 of new lemmas (word share 0.46, lift 0.91); adoption 0.84
  team B: 495 new lemmas; adopted by another role later 0.91
    B1           introduces 0.29 of new lemmas (word share 0.28, lift 1.02); adoption 0.96
    B2           introduces 0.26 of new lemmas (word share 0.18, lift 1.42); adoption 0.92
    B3           introduces 0.11 of new lemmas (word share 0.10, lift 1.08); adoption 0.98
    FACILITATOR  introduces 0.34 of new lemmas (word share 0.43, lift 0.79); adoption 0.83
  introductions within +/-30 s of an event: ratio 1.04 (p enrich=0.316); adoption of lemmas introduced near events vs elsewhere:
    near 0.92 (n=251) vs elsewhere 0.90 (n=714)
    logit adoption: near event OR=1.33 p=0.295; facilitator introducer OR=0.31 p=0.000

E. LEXICAL MARKERS (per 100 words, residualized on log words and speakers; standardized differences)
  marker              at event     2 min before      F2 minus F1   IDS minus review
  collective          +0.043           +0.001           +0.106**           -0.247**
  self                +0.054           -0.004           +0.066             +0.204**
  addressee           -0.089           -0.101           -0.180**           +0.396**
  hedge               +0.052           +0.008           +0.129**           +0.103  
  certainty           -0.015           +0.010           -0.024             +0.047  
  contrast            +0.078           +0.043            +0.095*           -0.062  
  action              +0.036           +0.008           -0.010             +0.087  
  question            -0.023           -0.033           -0.044             +0.332**
  (* p < .05, ** p < .01, Wilcoxon over 34 meetings)

Events: 913. Agenda relation: {'interior': 0.858, 'anticipates': 0.12, 'at': 0.022}
Aftershocks: 0.311 of events follow another within 30-75 s
Depth by agenda relation (mean z): {'anticipates': 0.093, 'at': 0.363, 'interior': -0.022}
Floor before -> after (share): floor_after      F1     F2    MIX | floor_before                      | F1            0.124  0.112  0.156 | F2            0.066  0.078  0.083 | MIX           0.135  0.110  0.138
Sample: 90 moments in 32 meetings; per stratum {'anticipates agenda transition': 10, 'interior, deepest': 10, 'first of an aftershock pair': 10, 'strong early warning': 10, 'no early warning (control)': 10, 'highest topic mixing': 10, 'followed by member questions': 10, 'long turn taken up, event follows': 10, 'long turn taken up, no event': 10}
```

## 18. Surrogate-event null, language channels, longitudinal panel
```
Meetings 34; surrogate sets per meeting 20; quietest members {'A': 'A3', 'B': 'B3'}

EVENT-ANCHORED STATISTICS: observed vs surrogate events (z; p for observed above / below surrogates)
  agenda_coinc    observed 0.079 vs surrogate 0.055 (ratio 1.43, z +2.7, p_high 0.048, p_low 1.000)
  agenda_anticip  observed 0.067 vs surrogate 0.042 (ratio 1.60, z +3.9, p_high 0.048, p_low 1.000)
  llm_coinc       observed 0.243 vs surrogate 0.167 (ratio 1.45, z +5.6, p_high 0.048, p_low 1.000)
  member_q45      observed 0.964 vs surrogate 0.671 (ratio 1.44, z +10.2, p_high 0.048, p_low 1.000)
  open_dur        observed 9.381 vs surrogate 11.035 (ratio 0.85, z -2.3, p_high 0.952, p_low 0.095)
  open_question   observed 0.320 vs surrogate 0.367 (ratio 0.87, z -2.7, p_high 1.000, p_low 0.048)
  init_fac        observed 0.344 vs surrogate 0.335 (ratio 1.03, z +0.4, p_high 0.333, p_low 0.714)
  init_quiet      observed 0.150 vs surrogate 0.141 (ratio 1.06, z +0.7, p_high 0.286, p_low 0.762)
  floor_coinc     observed 0.373 vs surrogate 0.478 (ratio 0.78, z -6.5, p_high 1.000, p_low 0.048)

EVENT SIGNATURE (within-meeting z; observed minus surrogate; lags with observed outside the surrogate 95 % band marked)
  novelty_res       -120:-0.04 -90:-0.04 -60:-0.08 -30:-0.10* +0:-0.07 +30:-0.03 +60:-0.03 +90:-0.02 +120:-0.04
  topic_entropy_res -120:-0.00 -90:+0.01 -60:+0.09* -30:+0.21* +0:+0.27* +30:+0.13* +60:+0.03 +90:-0.00 +120:-0.01
  sem_shift         -120:-0.02 -90:-0.05 -60:-0.09* -30:-0.16* +0:-0.07* +30:-0.16* +60:-0.15* +90:+0.00 +120:+0.01
  ret_res           -120:+0.05 -90:+0.08* -60:+0.16* -30:+0.19* +0:+0.30* +30:+0.19* +60:+0.04 +90:+0.01 +120:-0.03
  sentiment         -120:+0.03 -90:+0.04 -60:+0.04 -30:+0.06 +0:+0.07 +30:+0.05 +60:+0.07* +90:+0.06* +120:+0.07
  collective        -120:-0.05 -90:-0.01 -60:+0.00 -30:+0.02 +0:+0.05 +30:+0.05 +60:+0.06* +90:+0.04 +120:+0.04
  question          -120:+0.01 -90:+0.04* -60:+0.03 -30:+0.07* +0:+0.07* +30:+0.04 +60:+0.02 +90:-0.00 +120:-0.03
  lsm_res           -120:+0.03 -90:+0.03 -60:+0.05* -30:+0.02 +0:-0.03 +30:-0.07* +60:-0.00 +90:-0.04 +120:-0.08*
  ttr_res           -120:-0.05* -90:-0.00 -60:-0.04 -30:+0.03 +0:+0.03 +30:-0.00 +60:+0.01 +90:+0.02 +120:+0.02
  entropy           (definitional) -120:+0.08* -90:+0.08* -60:+0.19* -30:+0.41* +0:+0.72* +30:+0.48* +60:+0.22* +90:+0.12* +120:+0.13*
  det               (definitional) -120:-0.06 -90:-0.09* -60:-0.23* -30:-0.58* +0:-0.82* +30:-0.80* +60:-0.37* +90:-0.14* +120:-0.12*
  top_share         (definitional) -120:-0.03 -90:-0.05* -60:-0.15* -30:-0.32* +0:-0.53* +30:-0.32* +60:-0.09* +90:-0.07* +120:-0.08*
  switch            (definitional) -120:+0.07* -90:+0.10* -60:+0.23* -30:+0.54* +0:+0.83* +30:+0.76* +60:+0.37* +90:+0.14* +120:+0.13*

(1) TRAJECTORIES OVER WEEKS (Kendall tau per team; q = BH-FDR across all measures; * q < .05, + p < .05)
  turn-taking     entropy                            A -0.10   B -0.16   week x team p=0.635
  turn-taking     entropy_sd                         A +0.18   B -0.03   week x team p=0.249
  turn-taking     det                                A +0.19   B +0.16   week x team p=0.536
  turn-taking     switch                             A -0.25   B -0.25   week x team p=0.408
  turn-taking     active                             A -0.57*  B -0.40+  week x team p=0.905
  turn-taking     F1                                 A +0.32   B +0.26   week x team p=0.509
  turn-taking     F2                                 A -0.40+  B -0.24   week x team p=0.810
  floor & roles   fac_word_share                     A +0.12   B +0.50+  week x team p=0.051
  floor & roles   member_gini                        A -0.09   B +0.18   week x team p=0.639
  floor & roles   centralization                     A +0.25   B +0.41+  week x team p=0.358
  agenda & events ids_share                          A -0.18   B +0.16   week x team p=0.171
  agenda & events event_rate                         A +0.06   B -0.18   week x team p=0.182
  agenda & events event_excess                       A +0.01   B -0.16   week x team p=0.153
  agenda & events event_depth                        A +0.01   B +0.07   week x team p=0.665
  agenda & events events_anticipate_agenda           A -0.04   B -0.39+  week x team p=0.230
  content         novelty                            A -0.26   B -0.07   week x team p=0.276
  content         topic_mixing                       A +0.00   B +0.13   week x team p=0.644
  content         sem_shift                          A +0.25   B +0.26   week x team p=0.355
  content         return_earlier                     A -0.22   B -0.28   week x team p=0.418
  content         new_lemmas_per_h                   A -0.51+  B -0.45+  week x team p=0.973
  content         ttr                                A +0.21   B +0.12   week x team p=0.837
  language        sentiment                          A -0.35   B -0.09   week x team p=0.244
  language        sentiment_sd                       A -0.10   B +0.18   week x team p=0.258
  language        collective                         A -0.18   B -0.41+  week x team p=0.418
  language        question                           A +0.10   B +0.21   week x team p=0.526
  language        lsm                                A +0.18   B +0.06   week x team p=0.616
  continuity      carryover_prev                     A +0.15   B +0.03   week x team p=0.960
  continuity      recurrence_all_prior               A +0.15   B -0.50+  week x team p=0.008
  outcomes        rating_mean                        A +0.23   B +0.15   week x team p=0.939
  outcomes        n_todos_assigned                   A -0.06   B -0.20   week x team p=0.563
  outcomes        n_issues_raised                    A -0.28   B +0.18   week x team p=0.078
  outcomes        issue_resolution_rate_same_meeting A +0.25   B +0.29   week x team p=0.596
  outcomes        todo_completion_rate               A +0.22   B -0.14   week x team p=0.329

(2) VARIANCE OF WINDOW-LEVEL CHANNELS: between teams / between meetings within team / within meetings
          channel  between_team  between_meeting  within_meeting
          entropy         0.013            0.095           0.892
              det         0.033            0.091           0.875
        top_share         0.022            0.046           0.932
           switch         0.039            0.117           0.844
      novelty_res         0.000            0.000           1.000
topic_entropy_res         0.000            0.000           1.000
        sem_shift         0.000            0.046           0.953
          ret_res         0.008            0.049           0.944
        sentiment         0.003            0.055           0.942
       collective         0.007            0.065           0.928
         question         0.012            0.077           0.911
          lsm_res         0.010            0.017           0.973
          ttr_res         0.001            0.052           0.947

(3) TEAM SIGNATURE: leave-one-meeting-out classification of team (accuracy; permutation p, 500)
  turn-taking only   accuracy 0.68 (permutation p=0.030)
  floor & roles      accuracy 0.62 (permutation p=0.119)
  content            accuracy 0.59 (permutation p=0.214)
  language           accuracy 0.74 (permutation p=0.010)

(4) CONVERGENCE: distance between the teams' standardized profiles at the same week index
  weeks 17; distance first third 1.41, last third 1.48; trend tau=-0.04 p=0.839

(5) INTER-MEETING LINKS
  lag-1 stability (mean of the two teams' Spearman rho between consecutive meetings): new_lemmas_per_h +0.61, recurrence_all_prior +0.42, collective +0.31, centralization +0.29, fac_word_share +0.29, sem_shift +0.23, active +0.22, n_issues_raised +0.17, events_anticipate_agenda +0.15, n_todos_assigned +0.12, ids_share +0.08, rating_mean +0.04, event_rate +0.03, sentiment +0.00, carryover_prev -0.03, ttr -0.03, sentiment_sd -0.05, F2 -0.06, novelty -0.06, switch -0.07, todo_completion_rate -0.08, event_excess -0.10, topic_mixing -0.10, member_gini -0.11, return_earlier -0.11, event_depth -0.14, F1 -0.18, question -0.19, issue_resolution_rate_same_meeting -0.19, entropy_sd -0.21, lsm -0.30, entropy -0.43, det -0.45
  cross-lagged (standardized beta of X in meeting w predicting Y in meeting w+1, controlling Y in w and team); top 12:
    novelty              -> next sentiment              beta=+0.45 p=0.011 q=1.00 n=32
    F2                   -> next event_rate             beta=+0.43 p=0.041 q=1.00 n=32
    F2                   -> next rating_mean            beta=+0.53 p=0.067 q=1.00 n=28
    lsm                  -> next centralization         beta=+0.35 p=0.086 q=1.00 n=32
    lsm                  -> next fac_word_share         beta=+0.38 p=0.090 q=1.00 n=32
    topic_mixing         -> next event_rate             beta=+0.29 p=0.108 q=1.00 n=32
    collective           -> next fac_word_share         beta=-0.42 p=0.111 q=1.00 n=32
    n_issues_raised      -> next fac_word_share         beta=+0.27 p=0.120 q=1.00 n=32
    n_todos_assigned     -> next sentiment              beta=-0.31 p=0.136 q=1.00 n=32
    n_issues_raised      -> next event_rate             beta=-0.28 p=0.137 q=1.00 n=32
    centralization       -> next sentiment              beta=-0.32 p=0.145 q=1.00 n=32
    n_todos_assigned     -> next event_rate             beta=-0.30 p=0.151 q=1.00 n=32

(6) CROSS-FAMILY LINKS AT THE MEETING LEVEL (team-demeaned Spearman, BH-FDR across all pairs); q < .10:
  entropy_sd                 ~ event_depth                    rho=+0.78 q=0.000
  fac_word_share             ~ collective                     rho=-0.60 q=0.005
  F2                         ~ centralization                 rho=-0.59 q=0.007
  switch                     ~ sem_shift                      rho=-0.59 q=0.007
  switch                     ~ member_gini                    rho=-0.58 q=0.007
  active                     ~ centralization                 rho=-0.58 q=0.007
  F1                         ~ return_earlier                 rho=-0.58 q=0.008
  active                     ~ return_earlier                 rho=+0.56 q=0.012
  switch                     ~ return_earlier                 rho=+0.55 q=0.014
  det                        ~ return_earlier                 rho=-0.55 q=0.015
  entropy                    ~ member_gini                    rho=-0.54 q=0.021
  F2                         ~ sem_shift                      rho=-0.53 q=0.025
  fac_word_share             ~ question                       rho=+0.52 q=0.028
  entropy                    ~ centralization                 rho=-0.52 q=0.029
  fac_word_share             ~ recurrence_all_prior           rho=-0.51 q=0.045
  F2                         ~ return_earlier                 rho=+0.50 q=0.045
  topic_mixing               ~ collective                     rho=-0.49 q=0.047
  det                        ~ member_gini                    rho=+0.49 q=0.051
  det                        ~ sem_shift                      rho=+0.48 q=0.055
  det                        ~ centralization                 rho=+0.48 q=0.055
  F1                         ~ centralization                 rho=+0.48 q=0.055
  active                     ~ sem_shift                      rho=-0.47 q=0.065
  member_gini                ~ lsm                            rho=+0.47 q=0.067
  F1                         ~ sem_shift                      rho=+0.46 q=0.072
  switch                     ~ centralization                 rho=-0.46 q=0.075
  det                        ~ sentiment_sd                   rho=+0.46 q=0.075
  active                     ~ fac_word_share                 rho=-0.46 q=0.075
  member_gini                ~ topic_mixing                   rho=-0.45 q=0.078
  return_earlier             ~ collective                     rho=+0.45 q=0.088
  entropy                    ~ sem_shift                      rho=-0.45 q=0.088
  topic_mixing               ~ lsm                            rho=-0.44 q=0.093
  event_depth                ~ question                       rho=-0.44 q=0.094
  F2                         ~ sentiment_sd                   rho=-0.44 q=0.096

(LLM topics, qualitative side) trajectories: llm_topics_per_h A -0.04 B -0.10, llm_problem_share A +0.13 B +0.21, llm_decision_share A +0.11 B +0.04

Moment-level links (mean within-meeting Spearman; sign agreement over meetings; Wilcoxon p). |rho| >= .10 and p < .001:
  switch             ~ topic_entropy_res  rho=+0.27  34/34  p=1.2e-10
  F1                 ~ topic_entropy_res  rho=-0.15  34/34  p=1.2e-10
  entropy            ~ ret_res            rho=+0.32  34/34  p=1.2e-10
  top_share          ~ ret_res            rho=-0.30  34/34  p=1.2e-10
  F1                 ~ ret_res            rho=-0.24  34/34  p=1.2e-10
  switch             ~ ret_res            rho=+0.38  34/34  p=1.2e-10
  det                ~ ret_res            rho=-0.37  34/34  p=1.2e-10
  det                ~ topic_entropy_res  rho=-0.28  34/34  p=1.2e-10
  topic_entropy_res  ~ ret_res            rho=+0.20  33/34  p=2.3e-10
  top_share          ~ topic_entropy_res  rho=-0.18  33/34  p=2.3e-10
  sem_shift          ~ ttr_res            rho=+0.19  33/34  p=2.3e-10
  entropy            ~ topic_entropy_res  rho=+0.18  33/34  p=3.5e-10
  F2                 ~ ret_res            rho=+0.18  32/34  p=8.1e-10
  collective         ~ question           rho=-0.27  33/34  p=2.9e-09
  sem_shift          ~ ret_res            rho=-0.19  33/34  p=6.4e-09
  sentiment          ~ question           rho=-0.22  30/34  p=1.6e-08
  novelty_res        ~ topic_entropy_res  rho=-0.15  30/34  p=2.9e-08
  novelty_res        ~ ttr_res            rho=+0.12  31/34  p=2.9e-08
  switch             ~ sem_shift          rho=-0.15  31/34  p=5.2e-08
  sentiment          ~ collective         rho=+0.19  32/34  p=6.2e-08
  top_share          ~ sem_shift          rho=+0.13  30/34  p=2.0e-07
  det                ~ sem_shift          rho=+0.13  30/34  p=1.3e-06
  sentiment          ~ ttr_res            rho=+0.13  26/34  p=1.9e-06
  novelty_res        ~ collective         rho=-0.14  28/34  p=3.2e-06
  entropy            ~ sem_shift          rho=-0.12  29/34  p=4.1e-06
  ret_res            ~ collective         rho=+0.13  27/34  p=4.7e-05
  entropy            ~ collective         rho=+0.13  29/34  p=5.6e-05
  collective         ~ ttr_res            rho=-0.12  25/34  p=1.4e-04
```
Lag-1 permutation tests (5,000, order shuffled within team): entropy −.43 (p = .030), %DET −.45 (p = .024), facilitator word share +.29 (p = .043), centralization +.29 (p = .036), "a gente" +.31 (p = .026).

## 19. Persons, emotions and decision moments
```
D. DECISION MOMENTS (lexicons)
  utterances flagged: agreement 0.978% (n=171), commitment 0.750% (n=131), deadline 1.751% (n=306)
  convergent validity: agreement  per hour ~ to-dos assigned (Study 8) rho=-0.24 p=0.165 n=34
  convergent validity: commitment per hour ~ to-dos assigned (Study 8) rho=+0.32 p=0.061 n=34
  convergent validity: deadline   per hour ~ to-dos assigned (Study 8) rho=+0.02 p=0.915 n=34
  convergent validity: any        per hour ~ to-dos assigned (Study 8) rho=+0.00 p=0.983 n=34
  share of utterances flagged, by stage group:           agreement  commitment  deadline | grp                                       | IDS            0.98        0.78      1.76 | conclude       1.01        0.50      2.52 | other          0.64        0.41      1.78 | review         1.16        0.90      1.56
  agreement  by floor state (share / share of all utterances): F1 1.15, MIX 0.90, F2 1.00
  commitment by floor state (share / share of all utterances): F1 1.41, MIX 1.04, F2 0.59
  deadline   by floor state (share / share of all utterances): F1 1.43, MIX 1.00, F2 0.62
  agreement  utterances within 60 s after an event: 0.392 vs surrogate events 0.258 (ratio 1.52, z +3.9)
  commitment utterances within 60 s after an event: 0.275 vs surrogate events 0.250 (ratio 1.10, z +0.5)
  deadline   utterances within 60 s after an event: 0.297 vs surrogate events 0.245 (ratio 1.21, z +1.9)
  commitment share / word share by role: A-A1: 0.25/0.28, A-A2: 0.16/0.18, A-A3: 0.04/0.08, A-FACILITATOR: 0.55/0.46, B-B1: 0.25/0.28, B-B2: 0.30/0.18, B-B3: 0.09/0.10, B-FACILITATOR: 0.36/0.43
  commit_h in week w -> to-do completion in w+1: beta=+2.39 p=0.665 n=26
  agree_h in week w -> to-do completion in w+1: beta=-4.46 p=0.394 n=26
  team A trends over weeks: commitments/h tau=+0.09 (p=0.655); agreements/h tau=-0.26 (p=0.151)
  team B trends over weeks: commitments/h tau=-0.18 (p=0.349); agreements/h tau=+0.06 (p=0.776)

E. EMOTIONS (categories with mean probability >= .02: admiration, approval, confusion, curiosity, disapproval, optimism, realization)
  emotion             F2-F1  IDS-review  event signature at -30/0/+30/+60 s (observed minus surrogate; * outside surrogate 95 %)   weekly tau A / B
  admiration      +0.12* -0.12         +0.08  +0.09  +0.06  +0.02       -0.22  / +0.12 
  approval        +0.30**+0.04         +0.19* +0.15* +0.14* +0.11*      -0.37+ / +0.10 
  confusion       -0.21**+0.40**       -0.09* -0.10* -0.07  -0.03       +0.01  / +0.26 
  curiosity       -0.20**+0.33**       -0.07* -0.09* -0.12* -0.11*      -0.22  / +0.01 
  disapproval     +0.25**+0.11*        +0.12* +0.14* +0.14* +0.12*      +0.22  / -0.03 
  optimism        +0.13**-0.10         +0.06* +0.02  +0.03  +0.01       -0.22  / +0.21 
  realization     +0.10  +0.04         -0.00  +0.03  +0.05  +0.05       -0.03  / +0.16 

P. PERSON TRAJECTORIES (per role and meeting; Kendall tau over weeks; * q < .05 within the person table, + p < .05)
var              word_share    q100  col100 long_per_h    sent  commit emo_curiosity emo_confusion emo_approval emo_annoyance emo_optimism
team role                                                                                                                                 
A    A1              +0.18   -0.09   -0.41+     +0.18   -0.05   +0.18         -0.09         -0.28        -0.16         +0.18        -0.26 
     A2              +0.16   +0.54+  +0.26      +0.23   +0.09   -0.06         -0.01         -0.16        -0.06         +0.07        -0.18 
     A3              -0.12   -0.01   -0.10      -0.08   +0.10   -0.19         -0.20         -0.09        -0.41+        -0.09        -0.31 
     FACILITATOR     +0.12   -0.25   -0.24      -0.13   -0.21   -0.05         -0.22         +0.13        +0.16         +0.06        +0.01 
B    B1              -0.25   -0.28   -0.08      -0.13   -0.05   +0.03         -0.25         -0.18        +0.03         -0.25        +0.18 
     B2              +0.06   +0.26   +0.06      -0.21   +0.01   -0.04         +0.24         +0.41+       +0.35         -0.09        +0.29 
     B3              -0.32   +0.12   -0.03      -0.21   +0.22   +0.19         +0.27         -0.08        -0.03         +0.02        +0.02 
     FACILITATOR     +0.50+  -0.18   +0.06      +0.50+  -0.16   +0.01         +0.01         +0.41+       +0.13         -0.06        +0.15 
  meetings attended: A-A1 15, A-A2 17, A-A3 15, A-FACILITATOR 17, B-B1 16, B-B2 17, B-B3 16, B-FACILITATOR 17
  team A: member inequality (Gini of word shares) over weeks tau=-0.09 p=0.655; member ranking first vs second half: A1 0.33->0.32, A2 0.17->0.19, A3 0.11->0.06
  team B: member inequality (Gini of word shares) over weeks tau=+0.18 p=0.349; member ranking first vs second half: B1 0.33->0.27, B2 0.18->0.19, B3 0.14->0.08
```

## Midpoint transition (2026-11-01)

Script `midpoint_break.py`; output `results/midpoint_break.csv`, `results/midpoint_break_summary.txt`.
Test of Gersick's (1988) midpoint transition: step change beyond a linear trend in 24 meeting-level measures, planned
break after meeting 10 (calendar midpoint, also followed by the longest gap between meetings), scan over breaks 4-13,
2,000 residual permutations within team (joint across measures for the global test), BH-FDR across measures.

- Global test at the midpoint: pooled p = .71, Team A p = .22, Team B p = .99.
- No single measure survives correction (all q >= .26).
- Best break: meeting 9 in Team A, meeting 7 in Team B, neither beyond chance (sup p = .23 and .44).
- Reading: weekly change is a gradual drift, not a punctuated transition at the midpoint.

## 20. Rhythm-matched null (2026-11-04; `density_null/`)

For each real event, a pseudo-event is a turn onset drawn from the same within-meeting decile of local turn rate (turn onsets in
the surrounding 60 s); 100 sets, two-sided p = 2 min(b + 1)/(N + 1), smallest attainable .02. Ratios are observed over null.

| Statistic | Observed | / surrogate events | / turn onsets (p) | / rhythm-matched (p) | Team A (p) | Team B (p) |
|---|---|---|---|---|---|---|
| Event within ±30 s of a stage onset | 0.079 | 1.43 | 1.25 (0.16) | 1.18 (0.20) | 0.91 (0.85) | 1.41 (0.04) |
| Event 15-60 s before the next stage | 0.067 | 1.60 | 1.47 (0.02) | 1.43 (0.04) | 1.50 (0.08) | 1.38 (0.12) |
| Event within ±30 s of an LLM topic boundary | 0.243 | 1.45 | 1.20 (0.02) | 1.13 (0.12) | 1.11 (0.38) | 1.14 (0.12) |
| Members' questions in the 45 s after onset | 0.964 | 1.44 | 1.25 (0.02) | 1.21 (0.02) | 1.26 (0.02) | 1.18 (0.02) |
| Duration of the opening turn (s) | 9.381 | 0.85 | 1.39 (0.02) | 1.43 (0.02) | 1.50 (0.02) | 1.39 (0.02) |
| Opening turn is a question | 0.320 | 0.87 | 1.13 (0.02) | 1.13 (0.02) | 1.20 (0.04) | 1.08 (0.30) |
| Initiated by the facilitator | 0.344 | 1.03 | 0.98 (0.71) | 0.98 (0.79) | 1.03 (0.65) | 0.96 (0.46) |
| Initiated by the least-talkative member | 0.150 | 1.06 | 1.15 (0.08) | 1.13 (0.10) | 1.18 (0.20) | 1.07 (0.44) |
| Event within ±30 s of an extended floor turn | 0.373 | 0.78 | 0.94 (0.08) | 1.00 (1.00) | 0.93 (0.22) | 1.08 (0.24) |

Why the surrogate null is not enough: share of anchors with a real event within ±30 s.

| Anchor | Share | / surrogate events |
|---|---|---|
| random utterance | 0.365 | 1.37 |
| random clock time | 0.264 | 0.99 |
| surrogate event | 0.265 | 1.00 |
| turn-onset pseudo-event | 0.382 | 1.44 |
| rhythm-matched pseudo-event | 0.416 | 1.57 |

Content signature, real minus null in within-meeting z, 100 sets (`evnull_density_signature*.csv`, `rhythm_signature_by_scope.csv`):

| Channel | Onset, pooled (p) | Team A (p) | Team B (p) | +30 s, pooled (p) | Team A (p) | Team B (p) |
|---|---|---|---|---|---|---|
| Topic mixing | +.07 (.06) | +.08 (.08) | +.06 (.22) | +.08 (.02) | +.06 (.22) | +.09 (.06) |
| Return to earlier subjects | +.01 (.79) | +.05 (.40) | -.03 (.55) | +.03 (.32) | +.07 (.12) | -.01 (.83) |
| Semantic shift | +.06 (.10) | +.02 (.71) | +.09 (.02) | +.01 (.89) | +.01 (.81) | +.01 (.81) |

Single channel-lag p values are uncorrected. The global test (`forma_signature_global.py`: maximum |z| over four content channels
x 25 lags, `rhythm_signature_global.csv`) gives p = .11 pooled, .60 in Team A and .29 in Team B, and no channel leaves the null
band at the same lag in both teams. (Until 2026-12-17 the per-team values used 50 sets; the differences are the same.)

Decision lexicons in the 60 s after events, over the
rhythm-matched null: agreement 1.32 (p = 0.04); commitment 1.06 (p = 0.73); deadline 1.03 (p = 0.77).

## 21. Replication under pure Last-Speaker-Holds (2026-11-03; `lshpure_*.py`)

The headline statistics recomputed on the series in which the last speaker holds the floor until the next onset (981 events
against 913). Side-by-side table with per-team values: `results_lshpure/table_S1.md`. The event-anchored rows of that table use
surrogate events, not the rhythm-matched null of section 20, because its purpose is to compare representations under one null.
The direction is the same in every scope for excursion frequency, the relocation of the fixed point, agenda anticipation, members'
questions, centralization, and review against IDS. It differs in at least one scope for excursion size (not beyond the null under
either), the opening turn being a question, the two initiator shares, event pairing, the %DET-variance rise before isolated events,
the (null) weekly trend of the event rate, and the (null) midpoint step of %DET. The only reported effect that is lost is the
alternation of %DET between consecutive meetings (lag-1 rho -.02, p = .90, against -.40, p = .03).
