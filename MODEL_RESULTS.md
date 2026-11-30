# Final model confirmation — Phase 3

**Status: complete and ready for group integration.** Calendar 2012 was evaluated once with a protocol frozen before outcomes were computed. No 2012 tuning or model selection occurred. The original EDA/baseline notebooks and datasets remain unchanged; no commit, push, merge, remote change, or combined group notebook was created.

## Final interpretation

The unchanged smooth gate **confirms the 2011 overall improvements** under the prespecified rule. In 2012 its overall HR gain is **1.787 percentage points** (paired 95% CI **1.292 to 2.292**) and NDCG gain is **0.485 pp** (**0.262 to 0.703**). Both lower bounds exceed zero. Overall AUC improves by 0.037141 and MRR by 0.002241. The smooth gate remains the recommended model for this assignment's sampled-ranking objective.

This is not an improvement for every segment. Warm HR falls from **0.681905 to 0.675587**, a **−0.632 pp** change (CI **−1.072 to −0.178**); warm NDCG falls by **−0.286 pp** (**−0.504 to −0.072**). Cold HR rises from zero to **0.224238** and cold NDCG from zero to **0.073458**. All four history bands have positive HR point estimates and their unadjusted intervals exclude zero, but only the 20+ band has a strictly positive NDCG interval. These secondary intervals are descriptive and not multiplicity-adjusted.

The hard switch is a prespecified secondary comparator, not a replacement selected on 2012. Its overall HR/NDCG are **0.619922 / 0.449264**, and cold HR is **0.074768**. It has higher overall AUC and MRR than the smooth gate, illustrating that the primary HR/NDCG recommendation does not optimize every metric. The smooth gate's configuration has not changed.


## Frozen design

Primary model: smooth gate `g(n)=n/(n+5)`, `a=.25`, `d=.65`, rank-scaled ingredients+tags content, 50-review history cap, and warm score `.6*popularity + .4*BPR`. The hard-switch secondary uses the Phase 2 primary settings `a=.25,d=.65`. Popularity decay is 730 days; BPR has 64 factors, regularization .001, learning rate .02, batch size 512, 20 epochs, seed 158. Only the necessary pre-2012 components were fitted once; no Phase 2 search or training was repeated.

History is strictly before 2012-01-01; outcomes are calendar 2012. The sampler is unchanged: returning users, at most five positives each, one positive plus 100 unique negatives available by query date, excluding history and all evaluation-year positives. Candidate seed is **160**, extending seeds 158/159 for 2010/2011; ranking tie seed is **158**. Cold status and user histories remain fixed at January 1. Vocabulary and IDF use pre-cutoff recipes only. Source/implementation hashes and all choices are recorded in `CONFIRMATION_PROTOCOL.json`; full data hashes are retained in the confirmation record’s cache manifest.

All metrics use within-user means followed by equal-user averaging within each segment. Bootstrap paired user differences **1,000 times, seed 158**, with percentile two-sided 95% intervals. The co-primary success rule requires **both overall smooth-minus-fixed HR@10 and NDCG@10 lower bounds to exceed zero**. This is an intersection criterion, not a choice of whichever endpoint succeeds. Other metrics, segments, and hard switch are secondary and unadjusted. The stopping rule was one fixed comparison with no tuning, new seeds, expanded grids, or replacement after outcomes. That rule has been followed.

Protocol frozen at `2026-11-29T19:46:55.788171+00:00`; SHA-256 `91f8228be46a8006d62c739cefb0594a7a199593e57c877c9c4eeebfe451a563`. Candidate ndarray SHA-256: `ec35179259b5c532ed462ba14abf602cf841633e041d7ea7dcdbfabd3385b3a0`. The candidate checksum was recorded on the first construction, not claimed to be known before sampling.

Refit history: **905,490 interactions**. Calendar 2012 contains **56,410 valid interactions** before returning-user/query sampling. Evaluation: **14,691 queries**, **6,882 users**. Cold targets: **1,724 queries / 1,257 users**; warm targets: **12,967 / 6,478**. Segment user sets can overlap, so query weighting does not recover the overall macro-user mean.

## Separate yearly comparisons

Do not pool the three years. 2010 selected parameters; 2011 informed development; 2012 is the newly authorized confirmation year. Different cohorts and histories mean cross-year absolute changes are not themselves treatment effects.

| year | role | model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2010 | validation | Fixed hybrid | 31150 | 12592 | 0.774834 | 0.566112 | 0.404716 | 0.367581 |
| 2010 | validation | Hard switch | 31150 | 12592 | 0.824744 | 0.569731 | 0.405815 | 0.370701 |
| 2010 | validation | Smooth gate | 31150 | 12592 | 0.820583 | 0.581415 | 0.409827 | 0.371496 |
| 2011 | development | Fixed hybrid | 20313 | 8994 | 0.777452 | 0.559971 | 0.402690 | 0.367399 |
| 2011 | development | Hard switch | 20313 | 8994 | 0.828486 | 0.564782 | 0.404209 | 0.370816 |
| 2011 | development | Smooth gate | 20313 | 8994 | 0.819456 | 0.574168 | 0.405988 | 0.369400 |
| 2012 | confirmation | Fixed hybrid | 14691 | 6882 | 0.810862 | 0.616935 | 0.448531 | 0.408409 |
| 2012 | confirmation | Smooth gate | 14691 | 6882 | 0.848003 | 0.634803 | 0.453385 | 0.410650 |
| 2012 | confirmation | Hard switch | 14691 | 6882 | 0.856291 | 0.619922 | 0.449264 | 0.411145 |

## Complete 2012 metrics

| model | segment | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Fixed hybrid | All | 14691 | 6882 | 0.810862 | 0.616935 | 0.448531 | 0.408409 |
| Fixed hybrid | Warm items | 12967 | 6478 | 0.874976 | 0.681905 | 0.493614 | 0.447491 |
| Fixed hybrid | Cold items | 1724 | 1257 | 0.233968 | 0.000000 | 0.000000 | 0.012947 |
| Fixed hybrid | History 1 | 1563 | 1127 | 0.808901 | 0.604718 | 0.443154 | 0.406393 |
| Fixed hybrid | History 2-4 | 2303 | 1451 | 0.803432 | 0.606628 | 0.447154 | 0.409296 |
| Fixed hybrid | History 5-19 | 4048 | 2016 | 0.841265 | 0.660582 | 0.487764 | 0.445352 |
| Fixed hybrid | History 20+ | 6777 | 2288 | 0.789752 | 0.591033 | 0.417484 | 0.376288 |
| Smooth gate | All | 14691 | 6882 | 0.848003 | 0.634803 | 0.453385 | 0.410650 |
| Smooth gate | Warm items | 12967 | 6478 | 0.863375 | 0.675587 | 0.490759 | 0.444889 |
| Smooth gate | Cold items | 1724 | 1257 | 0.691104 | 0.224238 | 0.073458 | 0.060239 |
| Smooth gate | History 1 | 1563 | 1127 | 0.840623 | 0.619329 | 0.448001 | 0.408884 |
| Smooth gate | History 2-4 | 2303 | 1451 | 0.841103 | 0.627969 | 0.451618 | 0.410265 |
| Smooth gate | History 5-19 | 4048 | 2016 | 0.864359 | 0.677059 | 0.491013 | 0.445044 |
| Smooth gate | History 20+ | 6777 | 2288 | 0.841602 | 0.609528 | 0.424003 | 0.381458 |
| Hard switch | All | 14691 | 6882 | 0.856291 | 0.619922 | 0.449264 | 0.411145 |
| Hard switch | Warm items | 12967 | 6478 | 0.860171 | 0.676914 | 0.491963 | 0.445742 |
| Hard switch | Cold items | 1724 | 1257 | 0.790502 | 0.074768 | 0.022467 | 0.054539 |
| Hard switch | History 1 | 1563 | 1127 | 0.858892 | 0.608622 | 0.444330 | 0.409422 |
| Hard switch | History 2-4 | 2303 | 1451 | 0.848610 | 0.609212 | 0.447878 | 0.412387 |
| Hard switch | History 5-19 | 4048 | 2016 | 0.868068 | 0.661276 | 0.487426 | 0.446296 |
| Hard switch | History 20+ | 6777 | 2288 | 0.849505 | 0.595841 | 0.418948 | 0.380235 |

## Complete 2012 paired confidence intervals

Differences are model minus fixed hybrid in absolute metric units; multiply by 100 for percentage points.

| model | reference | segment | metric | users | difference | 95% low | 95% high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Smooth gate | Fixed hybrid | All | AUC | 6882 | 0.037141 | 0.033210 | 0.041267 |
| Smooth gate | Fixed hybrid | All | HR@10 | 6882 | 0.017868 | 0.012918 | 0.022924 |
| Smooth gate | Fixed hybrid | All | NDCG@10 | 6882 | 0.004854 | 0.002616 | 0.007033 |
| Smooth gate | Fixed hybrid | All | MRR | 6882 | 0.002241 | 0.000203 | 0.004221 |
| Hard switch | Fixed hybrid | All | AUC | 6882 | 0.045429 | 0.041825 | 0.048994 |
| Hard switch | Fixed hybrid | All | HR@10 | 6882 | 0.002986 | 0.001099 | 0.004995 |
| Hard switch | Fixed hybrid | All | NDCG@10 | 6882 | 0.000733 | 0.000125 | 0.001353 |
| Hard switch | Fixed hybrid | All | MRR | 6882 | 0.002737 | 0.002324 | 0.003139 |
| Smooth gate | Fixed hybrid | Warm items | AUC | 6478 | -0.011601 | -0.014056 | -0.008986 |
| Smooth gate | Fixed hybrid | Warm items | HR@10 | 6478 | -0.006319 | -0.010723 | -0.001781 |
| Smooth gate | Fixed hybrid | Warm items | NDCG@10 | 6478 | -0.002855 | -0.005040 | -0.000716 |
| Smooth gate | Fixed hybrid | Warm items | MRR | 6478 | -0.002602 | -0.004915 | -0.000209 |
| Hard switch | Fixed hybrid | Warm items | AUC | 6478 | -0.014805 | -0.015438 | -0.014184 |
| Hard switch | Fixed hybrid | Warm items | HR@10 | 6478 | -0.004991 | -0.006430 | -0.003617 |
| Hard switch | Fixed hybrid | Warm items | NDCG@10 | 6478 | -0.001651 | -0.002126 | -0.001170 |
| Hard switch | Fixed hybrid | Warm items | MRR | 6478 | -0.001749 | -0.002092 | -0.001457 |
| Smooth gate | Fixed hybrid | Cold items | AUC | 1257 | 0.457136 | 0.444598 | 0.468862 |
| Smooth gate | Fixed hybrid | Cold items | HR@10 | 1257 | 0.224238 | 0.202487 | 0.246099 |
| Smooth gate | Fixed hybrid | Cold items | NDCG@10 | 1257 | 0.073458 | 0.066332 | 0.080825 |
| Smooth gate | Fixed hybrid | Cold items | MRR | 1257 | 0.047292 | 0.044753 | 0.049823 |
| Hard switch | Fixed hybrid | Cold items | AUC | 1257 | 0.556534 | 0.551583 | 0.561657 |
| Hard switch | Fixed hybrid | Cold items | HR@10 | 1257 | 0.074768 | 0.061080 | 0.088391 |
| Hard switch | Fixed hybrid | Cold items | NDCG@10 | 1257 | 0.022467 | 0.018338 | 0.026484 |
| Hard switch | Fixed hybrid | Cold items | MRR | 1257 | 0.041592 | 0.040339 | 0.042909 |
| Smooth gate | Fixed hybrid | History 1 | AUC | 1127 | 0.031722 | 0.020860 | 0.043287 |
| Smooth gate | Fixed hybrid | History 1 | HR@10 | 1127 | 0.014611 | 0.000177 | 0.029933 |
| Smooth gate | Fixed hybrid | History 1 | NDCG@10 | 1127 | 0.004847 | -0.001422 | 0.011460 |
| Smooth gate | Fixed hybrid | History 1 | MRR | 1127 | 0.002491 | -0.003681 | 0.008370 |
| Hard switch | Fixed hybrid | History 1 | AUC | 1127 | 0.049991 | 0.040210 | 0.060345 |
| Hard switch | Fixed hybrid | History 1 | HR@10 | 1127 | 0.003904 | -0.001998 | 0.010131 |
| Hard switch | Fixed hybrid | History 1 | NDCG@10 | 1127 | 0.001175 | -0.000576 | 0.003057 |
| Hard switch | Fixed hybrid | History 1 | MRR | 1127 | 0.003028 | 0.002252 | 0.003955 |
| Smooth gate | Fixed hybrid | History 2-4 | AUC | 1451 | 0.037671 | 0.027873 | 0.047473 |
| Smooth gate | Fixed hybrid | History 2-4 | HR@10 | 1451 | 0.021342 | 0.009599 | 0.032336 |
| Smooth gate | Fixed hybrid | History 2-4 | NDCG@10 | 1451 | 0.004464 | -0.000324 | 0.009146 |
| Smooth gate | Fixed hybrid | History 2-4 | MRR | 1451 | 0.000969 | -0.003275 | 0.004861 |
| Hard switch | Fixed hybrid | History 2-4 | AUC | 1451 | 0.045178 | 0.036767 | 0.053782 |
| Hard switch | Fixed hybrid | History 2-4 | HR@10 | 1451 | 0.002584 | -0.002140 | 0.007685 |
| Hard switch | Fixed hybrid | History 2-4 | NDCG@10 | 1451 | 0.000724 | -0.000699 | 0.002254 |
| Hard switch | Fixed hybrid | History 2-4 | MRR | 1451 | 0.003091 | 0.002160 | 0.003998 |
| Smooth gate | Fixed hybrid | History 5-19 | AUC | 2016 | 0.023094 | 0.016539 | 0.029672 |
| Smooth gate | Fixed hybrid | History 5-19 | HR@10 | 2016 | 0.016477 | 0.008008 | 0.025240 |
| Smooth gate | Fixed hybrid | History 5-19 | NDCG@10 | 2016 | 0.003249 | -0.000889 | 0.007576 |
| Smooth gate | Fixed hybrid | History 5-19 | MRR | 2016 | -0.000307 | -0.004646 | 0.003811 |
| Hard switch | Fixed hybrid | History 5-19 | AUC | 2016 | 0.026804 | 0.021633 | 0.032199 |
| Hard switch | Fixed hybrid | History 5-19 | HR@10 | 2016 | 0.000694 | -0.002745 | 0.003853 |
| Hard switch | Fixed hybrid | History 5-19 | NDCG@10 | 2016 | -0.000338 | -0.001550 | 0.000749 |
| Hard switch | Fixed hybrid | History 5-19 | MRR | 2016 | 0.000945 | -0.000135 | 0.001814 |
| Smooth gate | Fixed hybrid | History 20+ | AUC | 2288 | 0.051849 | 0.045485 | 0.058147 |
| Smooth gate | Fixed hybrid | History 20+ | HR@10 | 2288 | 0.018495 | 0.010822 | 0.026568 |
| Smooth gate | Fixed hybrid | History 20+ | NDCG@10 | 2288 | 0.006519 | 0.003279 | 0.009896 |
| Smooth gate | Fixed hybrid | History 20+ | MRR | 2288 | 0.005170 | 0.002169 | 0.008203 |
| Hard switch | Fixed hybrid | History 20+ | AUC | 2288 | 0.059752 | 0.053346 | 0.065967 |
| Hard switch | Fixed hybrid | History 20+ | HR@10 | 2288 | 0.004808 | 0.001791 | 0.007642 |
| Hard switch | Fixed hybrid | History 20+ | NDCG@10 | 2288 | 0.001464 | 0.000546 | 0.002316 |
| Hard switch | Fixed hybrid | History 20+ | MRR | 2288 | 0.003947 | 0.003370 | 0.004521 |

## Runtime and verification

The fresh-kernel confirmation computation took **45.57 s**, with peak process RSS **3.284 GiB**. Including kernel startup, tests and figure rendering, execution took **47.95 s**. This was an uncached pre-2012 fit. Costs are single-run wall times, not repeated benchmarks.

| stage | seconds |
| --- | --- |
| popularity_fit_and_score | 0.013278 |
| bpr_fit | 27.129382 |
| bpr_score | 0.072475 |
| content_dictionary_preparation | 6.240653 |
| content_fit | 3.194578 |
| content_score | 1.883543 |
| bootstrap | 0.304332 |

All eight Phase 2 tests passed in the new fresh kernel. The final standalone suite also passes all 11 tests (eight Phase 2 plus three confirmation tests): `python -m unittest -v test_advanced_models test_confirmation`. The confirmation adds temporal-boundary checks, freeze integrity and selected-setting tamper checks, full candidate uniqueness/availability/exclusion checks, finite-score and cold-BPR-zero assertions. Saved query-level outputs independently reproduce every aggregate and paired interval to 1e-12 tolerance. All prior Phase 2 cells and outputs are preserved exactly. Original tracked files match HEAD byte-for-byte, and actual CSV hashes match the audit.

The notebook retains the executed Phase 2 history and appends three independently executable confirmation code cells. Start a fresh kernel and execute only the final confirmation section to avoid repeating Phase 2 experiments. Use the same pinned package versions listed below. Set `RECIPE_DATA_DIR` to actual CSVs and `RECIPE_CACHE_DIR` to a writable cache directory. Place `confirmation_utils.py`, `advanced_utils.py`, `test_advanced_models.py`, and `CONFIRMATION_PROTOCOL.json` alongside the notebook and original `models.ipynb`. Verified score caches avoid refitting on an exact reproducibility replay. Changing the frozen implementation requires explicit review, not silently rerunning confirmation.

| package | version |
| --- | --- |
| Python | 3.12.4 |
| numpy | 2.5.1 |
| pandas | 3.0.5 |
| scipy | 1.18.0 |
| scikit-learn | 1.9.0 |
| matplotlib | 3.11.2 |
| ipython | 9.2.0 |
| jinja2 | 3.1.6 |

## Limitations and conclusion

The new year confirms the selected model under this offline protocol, not full-catalog deployment performance. Negatives are sampled unobserved recipes rather than confirmed dislikes, and the inherited sampler excludes future positives within the evaluation year. Only returning users are included. Counts are fixed at cutoff; cold recipes need not be newly submitted. Metadata is a static snapshot and historical edits cannot be reconstructed. Rank normalization depends on the candidate set. Bootstrap intervals condition on one candidate sample, one model fit, and the fixed selection; they omit training/seed variability and do not guarantee warm-item noninferiority. The warm-item regression persists and must appear in the team conclusions.

No additional 2012 experiments are planned: the prespecified stopping rule has been reached. The selected smooth gate remains recommended for overall HR/NDCG and cold recovery, with its warm trade-off disclosed. The advanced-model contribution is ready to integrate; the final combined group notebook has intentionally not been created.

---

# Archived Phase 2 technical report

The following is the preserved historical Phase 2 report. Statements that 2012 was unevaluated and confirmation was future work describe the status at Phase 2 completion; the Phase 3 results above supersede that status.

# Phase 2: adaptive recipe recommendation models

Implementation and experiments completed on the local `nhan-advanced-models` branch, based on audited commit `512a2b94c09bd2023dc9dc3e32c3ac01603cfff0`. The original notebooks, CSVs/LFS pointers, and tracked files remain unchanged. No commit, push, merge, or remote modification was performed. **2012 has not been evaluated.**

## Recommendation and measured outcome

**Recommend Smooth gate (primary) for the next frozen confirmation experiment.** It meets the prespecified 2010 no-loss constraints and adds cold hits. This is a development-stage recommendation; 2011 was already inspected during the project and does not provide independent confirmation.

The representative uses `{"a": 0.25, "alpha": 5.0, "d": 0.65, "gate": "smooth", "scaling": "rank"}` with ingredients and tags, a 50-review user history cap, and the original 60/40 rank-scaled popularity/BPR warm branch.

**2010 validation:** overall HR@10 = 0.581415 (+1.530 pp (paired 95% CI +1.161 to +1.905) versus fixed), overall NDCG@10 = 0.409827 (+0.511 pp (paired 95% CI +0.346 to +0.677)). Warm HR@10 = 0.639112 (-1.593 pp (paired 95% CI -1.923 to -1.269)); cold HR@10 = 0.187257 (+18.726 pp (paired 95% CI +17.551 to +19.932)).

**2011 development:** overall HR@10 = 0.574168 (+1.420 pp (paired 95% CI +0.970 to +1.921) versus fixed), overall NDCG@10 = 0.405988 (+0.330 pp (paired 95% CI +0.144 to +0.525)). Warm HR@10 = 0.621965 (-1.496 pp (paired 95% CI -1.933 to -1.105)); cold HR@10 = 0.203792 (+20.379 pp (paired 95% CI +18.590 to +22.093)).

All table metrics below are fractions in [0,1]; **pp** means absolute percentage points. Differences and intervals use user-level pairing. A validation point estimate satisfying no-loss is not a statistical guarantee of noninferiority.

The gains do not hold for every group. Warm-item HR declines in both years. In 2011, users with exactly one prior review have a −0.677 pp NDCG change (95% CI −1.223 to −0.106); their HR change is −0.077 pp (−1.384 to +1.185). The primary rule constrains overall HR/NDCG, not warm-only or short-history outcomes.

## Implementation and safeguards

- `advanced_models.ipynb`: fresh-kernel setup/tests, baseline reuse, validation-only calibration, frozen choices, development comparisons, negative controls, ablations, three plots, complete segment tables, paired intervals, and measured provenance/costs.
- `advanced_utils.py`: hash-checked extraction of the original functions, integrity-checked score cache, candidate-level hard/smooth scoring, finite-score/dynamic-width evaluator wrapper, deterministic selection, freeze verification, label-independent shuffled control, and diagnostics.
- `test_advanced_models.py`: eight focused tests for invalid scores/shapes, AUC at 2/7/101/201 candidates, exact original tie/metric preservation, candidate/query permutation consistency, candidate-level gate arithmetic, shuffled-score/exposure invariance, both selection constraints, and rejection of 2012/unfrozen development.
- `MODEL_RESULTS.md`: this technical report. No original file was modified.

The reused baseline definitions are loaded by stable cell ID after verifying the entire original notebook SHA-256. The original preprocessing and feature construction run verbatim. Baseline hyperparameters remain fixed: popularity decay 730 days; BPR 64 factors, regularization .001, learning rate .02, batch size 512, 20 epochs, seed 158; content TF-IDF with a 50-review cap. The already-selected BPR is fitted once per cutoff when building the raw-score caches, which Phase 1 did not retain; the original BPR grid is not rerun.

Runtime assertions verify full data checksums, exact original candidate matrices, unique candidates, positive identity, submission-date availability, pre-cutoff history, held-out/history disjointness, five-query user cap, negative exclusions, warm/cold count consistency, finite scores, and baseline metric reproduction. Adaptive scoring receives only candidate score matrices and historical counts; it has no label, target-position, query rating, or evaluation-year history input. The evaluator alone knows the target position. All model score matrices use the same candidates and seeded original tie handling.

## Frozen protocol and selection

Validation uses history before 2010-01-01 and calendar 2010 queries. Development uses history before 2011-01-01 and calendar 2011 queries. Only users with earlier reviews are evaluated; every observed review is treated as an implicit interaction regardless of star rating. For each eligible query, sample one positive and 100 negatives, with at most five queries per user. Average queries within each user, then average users separately within each segment. User sets overlap across warm/cold segments, so query-count weighting does not reconstruct the overall macro-user mean.

For each candidate, `s = g(n) * (.6*p + .4*b) + (1-g(n)) * (a*c+d)`. Hard gate: `g = 1[n>0]`; smooth gate: `g=n/(n+alpha)`. Popularity and BPR use the original candidate-row rank scaling. Content uses either that same rank scaling or raw cosine. Counts use all pre-cutoff interactions. Vocabulary and IDF are fitted only on recipes submitted before cutoff; later recipes are transformed in that frozen space.

The prespecified 225 configurations cross hard plus smooth alpha {1,5,20,100}, rank slopes {.25,.5,.75,1,1.25} or cosine slopes {.5,1,2,4}, and offsets {−.25,0,.25,.5,.65}. No grid extension was made after looking at 2011. Primary selection maximizes cold HR with overall HR and NDCG each at least the fresh fixed baseline. Secondary selection permits at most .005 absolute loss in each. Ties prefer higher NDCG, then HR, then lexicographic gate/scaling and ascending alpha/a/d. The constant-cold control independently searches offsets {0,.25,.5,.65,.75,1} under the same budgets.

Fresh validation reference: HR@10 **0.566112081745**, NDCG@10 **0.404716176796**. Of 225 adaptive configurations, **19** satisfy the primary rule and **80** satisfy the secondary rule.

| choice | gate | alpha | scaling | a | d | HR@10 | NDCG@10 | Cold HR@10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| primary | smooth | 5.000000 | rank | 0.250000 | 0.650000 | 0.581415 | 0.409827 | 0.187257 |
| hard_primary | hard | 0.000000 | rank | 0.250000 | 0.650000 | 0.569731 | 0.405815 | 0.043094 |
| smooth_primary | smooth | 5.000000 | rank | 0.250000 | 0.650000 | 0.581415 | 0.409827 | 0.187257 |
| secondary | smooth | 5.000000 | rank | 0.250000 | 0.650000 | 0.581415 | 0.409827 | 0.187257 |
| hard_secondary | hard | 0.000000 | rank | 1.000000 | 0.000000 | 0.573256 | 0.400924 | 0.145833 |
| smooth_secondary | smooth | 5.000000 | rank | 0.250000 | 0.650000 | 0.581415 | 0.409827 | 0.187257 |

The smooth primary and secondary rows may be identical because the same configuration wins both budgets; they are not separate fits. Hard-switch secondary is labeled separately and must not be described as preserving baseline performance without its .005 allowance.

Selection artifact SHA-256: `59c5114cdcf7369a8c2c33e5e35e72232e9af54994858551de920be7cae98761`. Validation grid CSV SHA-256: `df9431c051f4ee65e9aa9315a2ba4331b40bbcfbe8607cae165751ccd61295e8`. The artifact was persisted before loading or computing adaptive development outcomes. On replay the entire validation search is repeated from checked baseline caches, and the same artifact and metrics must be recovered.

### Calibration alternatives

| gate | scaling | rule | feasible | alpha | a | d | HR@10 | NDCG@10 | Cold HR@10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hard | rank | primary | 3 | 0.000000 | 0.250000 | 0.650000 | 0.569731 | 0.405815 | 0.043094 |
| hard | rank | secondary | 13 | 0.000000 | 1.000000 | 0.000000 | 0.573256 | 0.400924 | 0.145833 |
| hard | cosine | primary | 1 | 0.000000 | 1.000000 | 0.500000 | 0.566381 | 0.404902 | 0.005042 |
| hard | cosine | secondary | 13 | 0.000000 | 1.000000 | 0.650000 | 0.570129 | 0.400318 | 0.107696 |
| smooth | rank | primary | 9 | 5.000000 | 0.250000 | 0.650000 | 0.581415 | 0.409827 | 0.187257 |
| smooth | rank | secondary | 24 | 5.000000 | 0.250000 | 0.650000 | 0.581415 | 0.409827 | 0.187257 |
| smooth | cosine | primary | 6 | 20.000000 | 0.500000 | 0.650000 | 0.573874 | 0.406270 | 0.070434 |
| smooth | cosine | secondary | 30 | 5.000000 | 1.000000 | 0.650000 | 0.578869 | 0.402303 | 0.157568 |

Cosine uses a wider slope grid because raw similarities are typically smaller than percentiles. Any preference here is conditional on these finite calibration grids; rank scaling is not claimed to dominate all possible cosine calibrations. The notebook includes the entire grid and two Pareto projections. Both overall constraints must hold simultaneously; a 2D frontier alone does not establish feasibility.

## Complete overall comparisons

### 2010 validation

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 31150 | 12592 | 0.751014 | 0.560311 | 0.402263 | 0.366083 |
| BPR | 31150 | 12592 | 0.807226 | 0.557423 | 0.395277 | 0.359446 |
| Content TF-IDF | 31150 | 12592 | 0.646320 | 0.239291 | 0.124920 | 0.114492 |
| Fixed hybrid | 31150 | 12592 | 0.774834 | 0.566112 | 0.404716 | 0.367581 |
| Hard switch (primary) | 31150 | 12592 | 0.824744 | 0.569731 | 0.405815 | 0.370701 |
| Hard switch (secondary) | 31150 | 12592 | 0.805125 | 0.573256 | 0.400924 | 0.362156 |
| Smooth gate (primary) | 31150 | 12592 | 0.820583 | 0.581415 | 0.409827 | 0.371496 |
| Smooth gate (secondary) | 31150 | 12592 | 0.820583 | 0.581415 | 0.409827 | 0.371496 |
| Constant cold control | 31150 | 12592 | 0.802781 | 0.566137 | 0.404806 | 0.368440 |
| Shuffled cold control | 31150 | 12592 | 0.810095 | 0.567855 | 0.405291 | 0.369373 |
| Ablation: no BPR | 31150 | 12592 | 0.815694 | 0.580105 | 0.410583 | 0.372625 |
| Ablation: no popularity | 31150 | 12592 | 0.815564 | 0.570291 | 0.401053 | 0.363751 |
| Ablation: no calibration | 31150 | 12592 | 0.790986 | 0.550082 | 0.370164 | 0.328942 |
| Ablation: ingredients | 31150 | 12592 | 0.819650 | 0.575586 | 0.407820 | 0.370904 |
| Ablation: tags | 31150 | 12592 | 0.816535 | 0.576858 | 0.407070 | 0.369328 |
| Ablation: no content variation | 31150 | 12592 | 0.813882 | 0.563922 | 0.400064 | 0.363703 |
| Ablation: constant gate | 31150 | 12592 | 0.781061 | 0.557010 | 0.347381 | 0.297472 |

### 2011 development-informed evaluation

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 20313 | 8994 | 0.753578 | 0.555433 | 0.399986 | 0.365177 |
| BPR | 20313 | 8994 | 0.806931 | 0.548134 | 0.391554 | 0.358124 |
| Content TF-IDF | 20313 | 8994 | 0.639391 | 0.236187 | 0.122508 | 0.111802 |
| Fixed hybrid | 20313 | 8994 | 0.777452 | 0.559971 | 0.402690 | 0.367399 |
| Hard switch (primary) | 20313 | 8994 | 0.828486 | 0.564782 | 0.404209 | 0.370816 |
| Hard switch (secondary) | 20313 | 8994 | 0.809043 | 0.569404 | 0.402123 | 0.365303 |
| Smooth gate (primary) | 20313 | 8994 | 0.819456 | 0.574168 | 0.405988 | 0.369400 |
| Smooth gate (secondary) | 20313 | 8994 | 0.819456 | 0.574168 | 0.405988 | 0.369400 |
| Constant cold control | 20313 | 8994 | 0.805590 | 0.559832 | 0.402533 | 0.367972 |
| Shuffled cold control | 20313 | 8994 | 0.808660 | 0.562779 | 0.402189 | 0.367398 |
| Ablation: no BPR | 20313 | 8994 | 0.816256 | 0.573555 | 0.407104 | 0.370768 |
| Ablation: no popularity | 20313 | 8994 | 0.810101 | 0.558591 | 0.395679 | 0.360958 |
| Ablation: no calibration | 20313 | 8994 | 0.786493 | 0.544923 | 0.378417 | 0.341210 |
| Ablation: ingredients | 20313 | 8994 | 0.820671 | 0.574120 | 0.405834 | 0.369145 |
| Ablation: tags | 20313 | 8994 | 0.814990 | 0.571110 | 0.404370 | 0.367991 |
| Ablation: no content variation | 20313 | 8994 | 0.817068 | 0.554903 | 0.396847 | 0.363139 |
| Ablation: constant gate | 20313 | 8994 | 0.781472 | 0.547691 | 0.345438 | 0.298416 |

The freshly reproduced 2011 fixed-hybrid HR/NDCG are 0.5599714625 / 0.4026896424, with warm HR 0.6369216015 and cold HR 0. These are the comparison values, not the historical notebook display (approximately 0.5598 / 0.4026). Phase 1 found exact repeatability in the current environment; the older saved-output difference has no verified single cause.

## Paired uncertainty

Use 1,000 paired user bootstraps, seed 158, percentile 95% intervals. Each model difference is averaged within user before resampling. The following key 2011 intervals use absolute metric units; multiply by 100 for pp. All four metrics and all seven segments for both years are available in the notebook and generated interval CSVs. The bootstrap is conditional on this candidate sample, fit, and selection; it does not incorporate hyperparameter-selection uncertainty, repeated comparisons, or seed variability.

| model | segment | metric | users | difference | 95% low | 95% high |
| --- | --- | --- | --- | --- | --- | --- |
| Hard switch (primary) | All | HR@10 | 8994 | 0.004811 | 0.003303 | 0.006538 |
| Hard switch (primary) | All | NDCG@10 | 8994 | 0.001519 | 0.001037 | 0.002069 |
| Hard switch (secondary) | All | HR@10 | 8994 | 0.009432 | 0.006502 | 0.012416 |
| Hard switch (secondary) | All | NDCG@10 | 8994 | -0.000566 | -0.002107 | 0.001050 |
| Smooth gate (primary) | All | HR@10 | 8994 | 0.014197 | 0.009705 | 0.019211 |
| Smooth gate (primary) | All | NDCG@10 | 8994 | 0.003298 | 0.001437 | 0.005250 |
| Smooth gate (secondary) | All | HR@10 | 8994 | 0.014197 | 0.009705 | 0.019211 |
| Smooth gate (secondary) | All | NDCG@10 | 8994 | 0.003298 | 0.001437 | 0.005250 |
| Constant cold control | All | HR@10 | 8994 | -0.000139 | -0.000568 | 0.000256 |
| Constant cold control | All | NDCG@10 | 8994 | -0.000156 | -0.000367 | 0.000052 |
| Shuffled cold control | All | HR@10 | 8994 | 0.002807 | -0.001390 | 0.007043 |
| Shuffled cold control | All | NDCG@10 | 8994 | -0.000501 | -0.002269 | 0.001333 |
| Hard switch (primary) | Warm items | HR@10 | 8342 | -0.002935 | -0.004032 | -0.001928 |
| Hard switch (primary) | Warm items | NDCG@10 | 8342 | -0.000788 | -0.001135 | -0.000444 |
| Hard switch (secondary) | Warm items | HR@10 | 8342 | -0.013370 | -0.015318 | -0.011435 |
| Hard switch (secondary) | Warm items | NDCG@10 | 8342 | -0.011855 | -0.012790 | -0.010938 |
| Smooth gate (primary) | Warm items | HR@10 | 8342 | -0.014956 | -0.019330 | -0.011049 |
| Smooth gate (primary) | Warm items | NDCG@10 | 8342 | -0.006340 | -0.008345 | -0.004428 |
| Smooth gate (secondary) | Warm items | HR@10 | 8342 | -0.014956 | -0.019330 | -0.011049 |
| Smooth gate (secondary) | Warm items | NDCG@10 | 8342 | -0.006340 | -0.008345 | -0.004428 |
| Constant cold control | Warm items | HR@10 | 8342 | -0.000144 | -0.000632 | 0.000290 |
| Constant cold control | Warm items | NDCG@10 | 8342 | -0.000168 | -0.000403 | 0.000050 |
| Shuffled cold control | Warm items | HR@10 | 8342 | -0.014956 | -0.019330 | -0.011049 |
| Shuffled cold control | Warm items | NDCG@10 | 8342 | -0.006340 | -0.008345 | -0.004428 |
| Hard switch (primary) | Cold items | HR@10 | 2136 | 0.058700 | 0.049859 | 0.068206 |
| Hard switch (primary) | Cold items | NDCG@10 | 2136 | 0.017428 | 0.014797 | 0.020231 |
| Hard switch (secondary) | Cold items | HR@10 | 2136 | 0.158497 | 0.143219 | 0.173357 |
| Hard switch (secondary) | Cold items | NDCG@10 | 2136 | 0.074609 | 0.067092 | 0.081873 |
| Smooth gate (primary) | Cold items | HR@10 | 2136 | 0.203792 | 0.185899 | 0.220928 |
| Smooth gate (primary) | Cold items | NDCG@10 | 2136 | 0.066930 | 0.061095 | 0.072711 |
| Smooth gate (secondary) | Cold items | HR@10 | 2136 | 0.203792 | 0.185899 | 0.220928 |
| Smooth gate (secondary) | Cold items | NDCG@10 | 2136 | 0.066930 | 0.061095 | 0.072711 |
| Constant cold control | Cold items | HR@10 | 2136 | 0.000000 | 0.000000 | 0.000000 |
| Constant cold control | Cold items | NDCG@10 | 2136 | 0.000000 | 0.000000 | 0.000000 |
| Shuffled cold control | Cold items | HR@10 | 2136 | 0.119343 | 0.106894 | 0.132306 |
| Shuffled cold control | Cold items | NDCG@10 | 2136 | 0.038335 | 0.034329 | 0.042486 |

## Negative controls and cold discrimination

Cold-only AUC compares each cold target only with cold negatives in its original candidate set, giving ties half credit. Its user mean excludes cold targets with no cold negative and reports the eligible query/user counts. Cold top-ten exposure is expected cold slots per query, with fractional allocation at score ties, averaged within user and then across all users. The shuffled control permutes only cold content values within each query using sorted candidate IDs and a seeded permutation. Warm scores and the cold score multiset remain unchanged, making exposure identical to the representative, while disrupting cold-item identity matching.

### 2010 validation

| model | cold_auc_queries | cold_auc_users | cold_only_AUC | cold_top10_slots |
| --- | --- | --- | --- | --- |
| Decay popularity | 4761 | 3504 | 0.500000 | 0.000000 |
| BPR | 4761 | 3504 | 0.500000 | 0.000000 |
| Content TF-IDF | 4761 | 3504 | 0.595620 | 1.151838 |
| Fixed hybrid | 4761 | 3504 | 0.500000 | 0.000000 |
| Hard switch (primary) | 4761 | 3504 | 0.595620 | 0.232339 |
| Hard switch (secondary) | 4761 | 3504 | 0.595620 | 1.102005 |
| Smooth gate (primary) | 4761 | 3504 | 0.595620 | 1.473107 |
| Smooth gate (secondary) | 4761 | 3504 | 0.595620 | 1.473107 |
| Constant cold control | 4761 | 3504 | 0.500000 | 0.000000 |
| Shuffled cold control | 4761 | 3504 | 0.503337 | 1.473107 |

### 2011 development

| model | cold_auc_queries | cold_auc_users | cold_only_AUC | cold_top10_slots |
| --- | --- | --- | --- | --- |
| Decay popularity | 2874 | 2136 | 0.500000 | 0.000000 |
| BPR | 2874 | 2136 | 0.500000 | 0.000000 |
| Content TF-IDF | 2874 | 2136 | 0.603472 | 0.806803 |
| Fixed hybrid | 2874 | 2136 | 0.500000 | 0.000000 |
| Hard switch (primary) | 2874 | 2136 | 0.603472 | 0.226888 |
| Hard switch (secondary) | 2874 | 2136 | 0.603472 | 0.822018 |
| Smooth gate (primary) | 2874 | 2136 | 0.603472 | 1.151893 |
| Smooth gate (secondary) | 2874 | 2136 | 0.603472 | 1.151893 |
| Constant cold control | 2874 | 2136 | 0.500000 | 0.000000 |
| Shuffled cold control | 2874 | 2136 | 0.499189 | 1.151893 |

The constant cold control selected `g=hard, a=0, d=.5` under both budgets. Its zero-slope cold-only AUC is exactly .5; its validation-tuned offset does not force high cold exposure. The separately reported “no content variation” ablation retains the representative gate and offset and removes only its slope. These controls answer different questions, so the shuffled control is the cleaner equal-exposure test of cold ranking information.

| split | model | reference | metric | users | difference | low | high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| validation | Smooth gate (primary) | Fixed hybrid | cold_only_auc | 3504 | 0.095620 | 0.085913 | 0.105750 |
| validation | Smooth gate (primary) | Fixed hybrid | cold_top10_slots | 12592 | 1.473107 | 1.458909 | 1.486585 |
| validation | Smooth gate (primary) | Shuffled cold control | cold_only_auc | 3504 | 0.092282 | 0.078925 | 0.105608 |
| validation | Smooth gate (primary) | Shuffled cold control | cold_top10_slots | 12592 | 0.000000 | 0.000000 | 0.000000 |
| validation | Smooth gate (primary) | Constant cold control | cold_only_auc | 3504 | 0.095620 | 0.085913 | 0.105750 |
| validation | Smooth gate (primary) | Constant cold control | cold_top10_slots | 12592 | 1.473107 | 1.458909 | 1.486585 |
| development | Smooth gate (primary) | Fixed hybrid | cold_only_auc | 2136 | 0.103472 | 0.089990 | 0.116836 |
| development | Smooth gate (primary) | Fixed hybrid | cold_top10_slots | 8994 | 1.151893 | 1.136378 | 1.166712 |
| development | Smooth gate (primary) | Shuffled cold control | cold_only_auc | 2136 | 0.104283 | 0.085694 | 0.121208 |
| development | Smooth gate (primary) | Shuffled cold control | cold_top10_slots | 8994 | 0.000000 | 0.000000 | 0.000000 |
| development | Smooth gate (primary) | Constant cold control | cold_only_auc | 2136 | 0.103472 | 0.089990 | 0.116836 |
| development | Smooth gate (primary) | Constant cold control | cold_top10_slots | 8994 | 1.151893 | 1.136378 | 1.166712 |

| model | reference | segment | metric | users | difference | 95% low | 95% high | split |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Smooth gate (primary) | Shuffled cold control | All | HR@10 | 12592 | 0.013560 | 0.010904 | 0.016369 | validation |
| Smooth gate (primary) | Shuffled cold control | All | NDCG@10 | 12592 | 0.004537 | 0.003658 | 0.005460 | validation |
| Smooth gate (primary) | Shuffled cold control | Cold items | HR@10 | 3504 | 0.087253 | 0.072911 | 0.102164 | validation |
| Smooth gate (primary) | Shuffled cold control | Cold items | NDCG@10 | 3504 | 0.029143 | 0.024319 | 0.033993 | validation |
| Smooth gate (primary) | Shuffled cold control | All | HR@10 | 8994 | 0.011389 | 0.008458 | 0.014197 | development |
| Smooth gate (primary) | Shuffled cold control | All | NDCG@10 | 8994 | 0.003799 | 0.002817 | 0.004734 | development |
| Smooth gate (primary) | Shuffled cold control | Cold items | HR@10 | 2136 | 0.084449 | 0.063636 | 0.104289 | development |
| Smooth gate (primary) | Shuffled cold control | Cold items | NDCG@10 | 2136 | 0.028596 | 0.021757 | 0.035095 | development |

**Finding:** on 2011, the representative and shuffled control each expose 1.151893 expected cold recipes in the top ten. Their cold-only AUCs are 0.603472 and 0.499189, respectively; the paired advantage is 0.104283 (95% CI 0.085694 to 0.121208). The representative also gains 8.445 pp mixed-candidate cold HR versus shuffled content (6.364 to 10.429). Thus content provides cold-candidate discrimination beyond equal-exposure promotion in this sample. This does not isolate personalization from recipe-level content attractiveness, and one shuffle seed is not a permutation test over many seeds.

## Targeted ablations

Every ablation retains the frozen representative settings unless the named component is changed. No ablation is retuned on either development outcomes or its own validation outcome. “No BPR” assigns warm-branch weight 1 to popularity; “no popularity” assigns it 1 to BPR. “No calibration” sets a=1,d=0. Ingredients/tags replace the combined content representation. “No content variation” sets a=0 and keeps d; “constant gate” replaces every g(n) by .5. These are local sensitivity comparisons, not optimized alternative architectures.

| model | val HR | val NDCG | dev HR | dev NDCG | dev warm HR | dev cold HR |
| --- | --- | --- | --- | --- | --- | --- |
| Smooth gate (primary) | 0.581415 | 0.409827 | 0.574168 | 0.405988 | 0.621965 | 0.203792 |
| Ablation: no BPR | 0.580105 | 0.410583 | 0.573555 | 0.407104 | 0.623901 | 0.188163 |
| Ablation: no popularity | 0.570291 | 0.401053 | 0.558591 | 0.395679 | 0.610213 | 0.162141 |
| Ablation: no calibration | 0.550082 | 0.370164 | 0.544923 | 0.378417 | 0.587095 | 0.213546 |
| Ablation: ingredients | 0.575586 | 0.407820 | 0.574120 | 0.405834 | 0.616757 | 0.232452 |
| Ablation: tags | 0.576858 | 0.407070 | 0.571110 | 0.404370 | 0.616571 | 0.214482 |
| Ablation: no content variation | 0.563922 | 0.400064 | 0.554903 | 0.396847 | 0.630334 | 0.000000 |
| Ablation: constant gate | 0.557010 | 0.347381 | 0.547691 | 0.345438 | 0.623755 | 0.000000 |

The following paired differences compare each ablation directly with the frozen representative, not with the fixed baseline:

| model | metric | users | difference | 95% low | 95% high |
| --- | --- | --- | --- | --- | --- |
| Ablation: no BPR | HR@10 | 8994 | -0.000613 | -0.003335 | 0.002233 |
| Ablation: no BPR | NDCG@10 | 8994 | 0.001116 | -0.000067 | 0.002356 |
| Ablation: no popularity | HR@10 | 8994 | -0.015577 | -0.019228 | -0.011907 |
| Ablation: no popularity | NDCG@10 | 8994 | -0.010309 | -0.011906 | -0.008735 |
| Ablation: no calibration | HR@10 | 8994 | -0.029245 | -0.034417 | -0.024274 |
| Ablation: no calibration | NDCG@10 | 8994 | -0.027570 | -0.030685 | -0.024553 |
| Ablation: ingredients | HR@10 | 8994 | -0.000048 | -0.003913 | 0.004055 |
| Ablation: ingredients | NDCG@10 | 8994 | -0.000154 | -0.001817 | 0.001586 |
| Ablation: tags | HR@10 | 8994 | -0.003058 | -0.006971 | 0.000282 |
| Ablation: tags | NDCG@10 | 8994 | -0.001617 | -0.003114 | -0.000237 |
| Ablation: no content variation | HR@10 | 8994 | -0.019265 | -0.023812 | -0.014926 |
| Ablation: no content variation | NDCG@10 | 8994 | -0.009141 | -0.011051 | -0.007479 |
| Ablation: constant gate | HR@10 | 8994 | -0.026477 | -0.031315 | -0.022179 |
| Ablation: constant gate | NDCG@10 | 8994 | -0.060550 | -0.064664 | -0.056548 |

**Findings:** calibration and candidate-dependent gating are consequential at this operating point: removing calibration loses 2.924 pp HR and 2.757 pp NDCG versus the representative; replacing the gate by .5 loses 2.648 pp HR and 6.055 pp NDCG. Removing popularity loses 1.558 pp HR and 1.031 pp NDCG. Those paired intervals exclude zero. Removing BPR changes HR by only −0.061 pp (CI −0.334 to +0.223) and NDCG by +0.112 pp (−0.007 to +0.236); these results do not establish BPR as essential to the adaptive model. It remains in the approved validation-selected architecture. Ingredients alone almost match combined features on development overall HR (difference −0.005 pp, CI −0.391 to +0.405); combined features performed better on validation and have higher development cold-only AUC. Tags alone lose 0.162 pp NDCG (−0.311 to −0.024). Feature ablations are not independent model-selection opportunities.

The chosen rank slope .25 and offset .65 lie on searched grid boundaries. This does not invalidate the prespecified comparison, but it limits claims of optimal calibration. At alpha=5 and slope=.25, raising d from .50 to .65 changes validation cold HR from 0.002473 to 0.187257 and overall HR/NDCG from 0.570399/0.404977 to 0.581415/0.409827. For smooth gates the offset also affects low-count warm recipes; it is not merely a cold-only intercept.

## Runtime and reproduction

This saved notebook run took **25.02 seconds** through artifact export, with process peak resident memory **2.530 GiB**. The validation grid/control search took 6.13 s; paired bootstraps took 8.61 s. These are local single-run wall times, not benchmark averages. Peak RSS includes interpreter/data/cache/experiment overhead and is not model parameter size.

Final fresh-kernel execution: **26.65 s** including kernel startup/shutdown, all **10 code cells completed**, and **8 tests passed**. The initial uncached experiment reached artifact export in **109.44 s**, peaking at **3.576 GiB**. Its final prose-summary cell had a formatting syntax error; that was corrected before the successful complete replays. The final notebook also includes added paired ablation-versus-parent intervals. All original metric/diagnostic/grid tables and the frozen selection record match byte-for-byte across fresh kernels; timings naturally differ.

| stage | seconds | cache_hit | original_compute_seconds | cache_key |
| --- | --- | --- | --- | --- |
| verify data and original preprocessing | 3.456582 | False | — | — |
| validation candidates and temporal checks | 1.641089 | False | — | — |
| validation baseline scores | 0.233727 | True | 42.026718 | e1f8eefc1bf563e8af99eb17d247a5574711deb223a6342cb44c8289540a4f19 |
| development candidates and temporal checks | 1.489551 | False | — | — |
| development baseline scores | 1.659623 | True | 38.513191 | 30607b0fa6a0db0c53bab255afd0dd704d4b063903ec73b964c665a7a84c5fbe |

Original uncached component times (seconds), retained in checked cache metadata:

| stage | validation | development |
| --- | --- | --- |
| popularity_fit_and_score | 0.016364 | 0.012523 |
| bpr_fit | 20.399027 | 23.840763 |
| bpr_score | 0.153029 | 0.112416 |
| ingredients_fit | 1.027856 | 1.074026 |
| ingredients_score | 3.008611 | 2.157773 |
| tags_fit | 2.029764 | 2.091470 |
| tags_score | 2.748785 | 1.935493 |
| both_fit | 3.007725 | 3.133086 |
| both_score | 3.368517 | 2.383364 |

Per-model combination costs exclude baseline fitting, feature preparation, and rank scaling. They include gate/calibration matrix construction (and the cold permutation for that control); evaluation/diagnostic times are reported separately. Every model shares the precomputed components.

| model | combination_seconds | evaluation_and_diagnostic_seconds |
| --- | --- | --- |
| Decay popularity | 0.000000 | 0.023841 |
| BPR | 0.000001 | 0.023247 |
| Content TF-IDF | 0.000001 | 0.023464 |
| Fixed hybrid | 0.002216 | 0.023575 |
| Hard switch (primary) | 0.009178 | 0.022519 |
| Hard switch (secondary) | 0.008914 | 0.022700 |
| Smooth gate (primary) | 0.009041 | 0.021872 |
| Smooth gate (secondary) | 0.009579 | 0.022043 |
| Constant cold control | 0.008059 | 0.022026 |
| Shuffled cold control | 0.210891 | 0.022524 |
| Ablation: no BPR | 0.008981 | 0.023215 |
| Ablation: no popularity | 0.009027 | 0.022987 |
| Ablation: no calibration | 0.009416 | 0.022802 |
| Ablation: ingredients | 0.009347 | 0.022161 |
| Ablation: tags | 0.008872 | 0.021720 |
| Ablation: no content variation | 0.009028 | 0.022851 |
| Ablation: constant gate | 0.004515 | 0.022495 |

From the repository directory, use the actual Git LFS data in `dataset/`, or set `RECIPE_DATA_DIR` to the existing CSV directory. Set `RECIPE_CACHE_DIR` to a writable cache directory if desired; its default is `../phase2_cache`. Install the versions below plus notebook execution dependencies, run `python -m unittest -v test_advanced_models`, then restart the Jupyter kernel and run every cell of `advanced_models.ipynb`. A missing CSV or LFS pointer in place of data fails with a clear message; nothing downloads or edits data automatically.

| package | version |
| --- | --- |
| Python | 3.12.4 |
| numpy | 2.5.1 |
| pandas | 3.0.5 |
| scipy | 1.18.0 |
| scikit-learn | 1.9.0 |
| matplotlib | 3.11.2 |
| ipython | 9.2.0 |
| jinja2 | 3.1.6 |

Cache keys include original source, full data, cutoff, exact candidate/history/query identities and dates, chosen baseline parameters, all three feature choices, and package versions. Loading uses `allow_pickle=False`, validates file SHA-256, array SHA-256, finite values, and matrix shape. Selection records include the helper hash and validation-grid hash; development requires an intact freeze. The original source/data hashes below are checked before training or cache use.

| file | bytes | sha256 |
| --- | --- | --- |
| RAW_recipes.csv | 294520189 | 6a8136d1da9e03396a9f52d72200b3fddb8fe103f11e1496effca30ac4e0539f |
| RAW_interactions.csv | 349436524 | 4e278d2f687b1020f5694e51003a7d6174344b51aebbdf4530de88b5c6a78ee4 |

Original `models.ipynb`: `88ec86ae6dddbfe0fb9b9ee530aef3894ecc1379ab550a7cdacf9234da965796`. Helper: `911ae00794c0d83f2859648fbbc658db6bc012d92804e9fc03433bb306965eed`.

| split | candidate ndarray SHA-256 |
| --- | --- |
| validation | 63d35f1d6ef227a79e0330cba74d96e06838f4c82591751ac216a6f14c487750 |
| development | 8513b7c5f7e754a0269d5c76af22a8efd985bd4206480a2d28259a285781c8f2 |

## Limitations and next steps

- This measures ranking against 100 sampled negatives, not retrieval or precision over the full catalog. Unobserved recipes are not confirmed dislikes.
- Negative sampling excludes the user’s positives from the entire evaluation year, including future interactions. The model cannot access those labels, but the candidate set is oracle-filtered.
- Histories are fixed at cutoff. “Cold” means no pre-cutoff interaction; many cold recipes were submitted before the cutoff, and their status does not update within the year.
- Only returning users are included; there is no claim about users with no history. Review occurrence is the implicit target, including low-star reviews.
- Ingredient/tag metadata is a static snapshot. Vocabulary/IDF are fit temporally, but historical metadata edits are unavailable.
- Within-query rank normalization depends on the sampled candidate set and is not a calibrated probability. A full-catalog deployment would need its scoring/normalization protocol specified separately.
- The finite calibration grid, single BPR/shuffle/tie seeds, and selection over 225 configurations limit robustness claims. The reported intervals are conditional and not multiplicity-corrected.
- 2011 was already inspected in Phase 1 and informed the project. No 2011 metric was used to alter this frozen Phase 2 grid or choices, but it remains development-informed.
- Next: preserve the chosen configuration and protocol, then obtain separate authorization for a one-time 2012 confirmation. If it fails, report that failure before considering additional models. No optional neural, logistic, or boosting models were introduced.

## Complete segment results

Every row reports the number of queries and distinct users in that model/segment. Warm/cold is the held-out target’s status; history bands refer to the user’s pre-cutoff interaction count. All four metrics use the same macro-user rule. Complete paired confidence intervals are embedded in notebook Section 6 and written to `validation_intervals.csv` and `development_intervals.csv` under the configured cache’s `results/` directory. The deliverable bundle includes these generated CSVs.

### 2010 validation

#### Warm items

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 26389 | 11634 | 0.866219 | 0.649125 | 0.463590 | 0.419635 |
| BPR | 26389 | 11634 | 0.828660 | 0.644354 | 0.455067 | 0.408617 |
| Content TF-IDF | 26389 | 11634 | 0.661238 | 0.252613 | 0.132424 | 0.120317 |
| Fixed hybrid | 26389 | 11634 | 0.862305 | 0.655044 | 0.466135 | 0.420815 |
| Hard switch (primary) | 26389 | 11634 | 0.831070 | 0.651391 | 0.465088 | 0.418243 |
| Hard switch (secondary) | 26389 | 11634 | 0.847989 | 0.637054 | 0.449125 | 0.404195 |
| Smooth gate (primary) | 26389 | 11634 | 0.843474 | 0.639112 | 0.460912 | 0.417741 |
| Smooth gate (secondary) | 26389 | 11634 | 0.843474 | 0.639112 | 0.460912 | 0.417741 |
| Constant cold control | 26389 | 11634 | 0.850060 | 0.655024 | 0.466240 | 0.420621 |
| Shuffled cold control | 26389 | 11634 | 0.843474 | 0.639069 | 0.460895 | 0.417734 |
| Ablation: no BPR | 26389 | 11634 | 0.842216 | 0.640936 | 0.463041 | 0.419855 |
| Ablation: no popularity | 26389 | 11634 | 0.833996 | 0.631203 | 0.452701 | 0.409433 |
| Ablation: no calibration | 26389 | 11634 | 0.833284 | 0.598937 | 0.405340 | 0.359434 |
| Ablation: ingredients | 26389 | 11634 | 0.837878 | 0.631336 | 0.458268 | 0.416791 |
| Ablation: tags | 26389 | 11634 | 0.838790 | 0.633200 | 0.457400 | 0.414991 |
| Ablation: no content variation | 26389 | 11634 | 0.839238 | 0.652675 | 0.460719 | 0.413695 |
| Ablation: constant gate | 26389 | 11634 | 0.861767 | 0.644926 | 0.401085 | 0.340988 |

#### Cold items

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 4761 | 3504 | 0.077230 | 0.000000 | 0.000000 | 0.010765 |
| BPR | 4761 | 3504 | 0.649087 | 0.000000 | 0.000000 | 0.028807 |
| Content TF-IDF | 4761 | 3504 | 0.548687 | 0.150400 | 0.075694 | 0.076527 |
| Fixed hybrid | 4761 | 3504 | 0.253983 | 0.000000 | 0.000000 | 0.013326 |
| Hard switch (primary) | 4761 | 3504 | 0.754894 | 0.043094 | 0.012724 | 0.047740 |
| Hard switch (secondary) | 4761 | 3504 | 0.528277 | 0.145833 | 0.069764 | 0.070302 |
| Smooth gate (primary) | 4761 | 3504 | 0.658802 | 0.187257 | 0.061402 | 0.055003 |
| Smooth gate (secondary) | 4761 | 3504 | 0.658802 | 0.187257 | 0.061402 | 0.055003 |
| Constant cold control | 4761 | 3504 | 0.505851 | 0.000000 | 0.000000 | 0.020115 |
| Shuffled cold control | 4761 | 3504 | 0.587387 | 0.100005 | 0.032259 | 0.041200 |
| Ablation: no BPR | 4761 | 3504 | 0.635140 | 0.169958 | 0.055316 | 0.051343 |
| Ablation: no popularity | 4761 | 3504 | 0.674873 | 0.154048 | 0.049193 | 0.051168 |
| Ablation: no calibration | 4761 | 3504 | 0.519320 | 0.211382 | 0.118330 | 0.108355 |
| Ablation: ingredients | 4761 | 3504 | 0.683356 | 0.198830 | 0.065842 | 0.058005 |
| Ablation: tags | 4761 | 3504 | 0.661991 | 0.198273 | 0.065705 | 0.057316 |
| Ablation: no content variation | 4761 | 3504 | 0.639533 | 0.000000 | 0.000000 | 0.027629 |
| Ablation: constant gate | 4761 | 3504 | 0.298368 | 0.000000 | 0.000000 | 0.014659 |

#### History 1

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 4001 | 2427 | 0.740632 | 0.543229 | 0.395353 | 0.362544 |
| BPR | 4001 | 2427 | 0.801782 | 0.544321 | 0.390012 | 0.356719 |
| Content TF-IDF | 4001 | 2427 | 0.611335 | 0.206036 | 0.108538 | 0.102700 |
| Fixed hybrid | 4001 | 2427 | 0.767307 | 0.551875 | 0.398951 | 0.364582 |
| Hard switch (primary) | 4001 | 2427 | 0.816602 | 0.555659 | 0.400109 | 0.367825 |
| Hard switch (secondary) | 4001 | 2427 | 0.798345 | 0.559793 | 0.393139 | 0.356321 |
| Smooth gate (primary) | 4001 | 2427 | 0.806599 | 0.564037 | 0.403360 | 0.368639 |
| Smooth gate (secondary) | 4001 | 2427 | 0.806599 | 0.564037 | 0.403360 | 0.368639 |
| Constant cold control | 4001 | 2427 | 0.795145 | 0.551669 | 0.399150 | 0.365708 |
| Shuffled cold control | 4001 | 2427 | 0.796965 | 0.548173 | 0.397903 | 0.366224 |
| Ablation: no BPR | 4001 | 2427 | 0.800913 | 0.558172 | 0.402513 | 0.369150 |
| Ablation: no popularity | 4001 | 2427 | 0.804474 | 0.554443 | 0.393190 | 0.358623 |
| Ablation: no calibration | 4001 | 2427 | 0.775357 | 0.528272 | 0.352192 | 0.312296 |
| Ablation: ingredients | 4001 | 2427 | 0.807535 | 0.554677 | 0.398848 | 0.365781 |
| Ablation: tags | 4001 | 2427 | 0.799318 | 0.558048 | 0.399488 | 0.365084 |
| Ablation: no content variation | 4001 | 2427 | 0.805145 | 0.546628 | 0.394218 | 0.361610 |
| Ablation: constant gate | 4001 | 2427 | 0.770522 | 0.533086 | 0.323851 | 0.275230 |

#### History 2-4

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 5977 | 3065 | 0.754959 | 0.566449 | 0.413884 | 0.379298 |
| BPR | 5977 | 3065 | 0.808702 | 0.561120 | 0.406489 | 0.372984 |
| Content TF-IDF | 5977 | 3065 | 0.639994 | 0.232447 | 0.122916 | 0.114162 |
| Fixed hybrid | 5977 | 3065 | 0.778121 | 0.572360 | 0.416206 | 0.380531 |
| Hard switch (primary) | 5977 | 3065 | 0.823557 | 0.575204 | 0.416995 | 0.383226 |
| Hard switch (secondary) | 5977 | 3065 | 0.804473 | 0.575193 | 0.411830 | 0.375681 |
| Smooth gate (primary) | 5977 | 3065 | 0.821218 | 0.583926 | 0.420474 | 0.384476 |
| Smooth gate (secondary) | 5977 | 3065 | 0.821218 | 0.583926 | 0.420474 | 0.384476 |
| Constant cold control | 5977 | 3065 | 0.803766 | 0.572632 | 0.416201 | 0.381113 |
| Shuffled cold control | 5977 | 3065 | 0.811742 | 0.572061 | 0.416553 | 0.382679 |
| Ablation: no BPR | 5977 | 3065 | 0.816383 | 0.585895 | 0.422033 | 0.385463 |
| Ablation: no popularity | 5977 | 3065 | 0.817215 | 0.570914 | 0.411173 | 0.376789 |
| Ablation: no calibration | 5977 | 3065 | 0.792762 | 0.552110 | 0.380299 | 0.341814 |
| Ablation: ingredients | 5977 | 3065 | 0.817371 | 0.577901 | 0.419013 | 0.384418 |
| Ablation: tags | 5977 | 3065 | 0.817572 | 0.573339 | 0.415622 | 0.381674 |
| Ablation: no content variation | 5977 | 3065 | 0.814895 | 0.571223 | 0.410877 | 0.375342 |
| Ablation: constant gate | 5977 | 3065 | 0.783068 | 0.561223 | 0.351739 | 0.301915 |

#### History 5-19

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 9472 | 3878 | 0.766376 | 0.580591 | 0.420555 | 0.383282 |
| BPR | 9472 | 3878 | 0.819050 | 0.580995 | 0.412402 | 0.373929 |
| Content TF-IDF | 9472 | 3878 | 0.667260 | 0.258488 | 0.135548 | 0.122675 |
| Fixed hybrid | 9472 | 3878 | 0.789450 | 0.586312 | 0.422882 | 0.384704 |
| Hard switch (primary) | 9472 | 3878 | 0.835315 | 0.589905 | 0.424032 | 0.387761 |
| Hard switch (secondary) | 9472 | 3878 | 0.820116 | 0.596368 | 0.420387 | 0.379945 |
| Smooth gate (primary) | 9472 | 3878 | 0.835109 | 0.606300 | 0.428941 | 0.388215 |
| Smooth gate (secondary) | 9472 | 3878 | 0.835109 | 0.606300 | 0.428941 | 0.388215 |
| Constant cold control | 9472 | 3878 | 0.814435 | 0.586191 | 0.422995 | 0.385567 |
| Shuffled cold control | 9472 | 3878 | 0.822612 | 0.591761 | 0.424124 | 0.385894 |
| Ablation: no BPR | 9472 | 3878 | 0.830339 | 0.605505 | 0.429832 | 0.389403 |
| Ablation: no popularity | 9472 | 3878 | 0.830617 | 0.598479 | 0.421069 | 0.380515 |
| Ablation: no calibration | 9472 | 3878 | 0.809434 | 0.579646 | 0.390969 | 0.346440 |
| Ablation: ingredients | 9472 | 3878 | 0.832830 | 0.598908 | 0.426482 | 0.387685 |
| Ablation: tags | 9472 | 3878 | 0.829750 | 0.603816 | 0.426495 | 0.385603 |
| Ablation: no content variation | 9472 | 3878 | 0.823673 | 0.584764 | 0.418343 | 0.380566 |
| Ablation: constant gate | 9472 | 3878 | 0.797816 | 0.585125 | 0.370364 | 0.318027 |

#### History 20+

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 11700 | 3222 | 0.736589 | 0.542929 | 0.374399 | 0.335478 |
| BPR | 11700 | 3222 | 0.795690 | 0.535402 | 0.367964 | 0.331190 |
| Content TF-IDF | 11700 | 3222 | 0.653486 | 0.247745 | 0.126374 | 0.113839 |
| Fixed hybrid | 11700 | 3222 | 0.759785 | 0.546581 | 0.376264 | 0.336913 |
| Hard switch (primary) | 11700 | 3222 | 0.819284 | 0.550843 | 0.377553 | 0.340418 |
| Hard switch (secondary) | 11700 | 3222 | 0.792809 | 0.553735 | 0.372990 | 0.332273 |
| Smooth gate (primary) | 11700 | 3222 | 0.813031 | 0.562166 | 0.381566 | 0.341176 |
| Smooth gate (secondary) | 11700 | 3222 | 0.813031 | 0.562166 | 0.381566 | 0.341176 |
| Constant cold control | 11700 | 3222 | 0.793570 | 0.546720 | 0.376336 | 0.337829 |
| Shuffled cold control | 11700 | 3222 | 0.803352 | 0.549907 | 0.377474 | 0.339204 |
| Ablation: no BPR | 11700 | 3222 | 0.808548 | 0.560547 | 0.382600 | 0.342835 |
| Ablation: no popularity | 11700 | 3222 | 0.804228 | 0.547708 | 0.373258 | 0.335035 |
| Ablation: no calibration | 11700 | 3222 | 0.778866 | 0.528999 | 0.349020 | 0.308176 |
| Ablation: ingredients | 11700 | 3222 | 0.815081 | 0.561065 | 0.381468 | 0.341711 |
| Ablation: tags | 11700 | 3222 | 0.812612 | 0.561928 | 0.381268 | 0.341191 |
| Ablation: no content variation | 11700 | 3222 | 0.807714 | 0.544915 | 0.372182 | 0.333912 |
| Ablation: constant gate | 11700 | 3222 | 0.766922 | 0.537182 | 0.333296 | 0.285260 |

### 2011 development

#### Warm items

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 17439 | 8342 | 0.857410 | 0.631749 | 0.452546 | 0.411186 |
| BPR | 17439 | 8342 | 0.823506 | 0.622051 | 0.442471 | 0.399982 |
| Content TF-IDF | 17439 | 8342 | 0.651054 | 0.248144 | 0.129073 | 0.116810 |
| Fixed hybrid | 17439 | 8342 | 0.854559 | 0.636922 | 0.455450 | 0.413041 |
| Hard switch (primary) | 17439 | 8342 | 0.830937 | 0.633987 | 0.454661 | 0.411010 |
| Hard switch (secondary) | 17439 | 8342 | 0.844068 | 0.623552 | 0.443595 | 0.401681 |
| Smooth gate (primary) | 17439 | 8342 | 0.835593 | 0.621965 | 0.449110 | 0.408492 |
| Smooth gate (secondary) | 17439 | 8342 | 0.835593 | 0.621965 | 0.449110 | 0.408492 |
| Constant cold control | 17439 | 8342 | 0.845870 | 0.636778 | 0.455282 | 0.412618 |
| Shuffled cold control | 17439 | 8342 | 0.835593 | 0.621965 | 0.449110 | 0.408491 |
| Ablation: no BPR | 17439 | 8342 | 0.835242 | 0.623901 | 0.451328 | 0.410724 |
| Ablation: no popularity | 17439 | 8342 | 0.823339 | 0.610213 | 0.439640 | 0.399690 |
| Ablation: no calibration | 17439 | 8342 | 0.821294 | 0.587095 | 0.409944 | 0.369046 |
| Ablation: ingredients | 17439 | 8342 | 0.833895 | 0.616757 | 0.447169 | 0.407624 |
| Ablation: tags | 17439 | 8342 | 0.832296 | 0.616571 | 0.446584 | 0.406886 |
| Ablation: no content variation | 17439 | 8342 | 0.837163 | 0.630334 | 0.448506 | 0.405760 |
| Ablation: constant gate | 17439 | 8342 | 0.852865 | 0.623755 | 0.391912 | 0.336186 |

#### Cold items

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 2874 | 2136 | 0.055168 | 0.000000 | 0.000000 | 0.010492 |
| BPR | 2874 | 2136 | 0.657161 | 0.000000 | 0.000000 | 0.029371 |
| Content TF-IDF | 2874 | 2136 | 0.559479 | 0.156586 | 0.076784 | 0.075999 |
| Fixed hybrid | 2874 | 2136 | 0.245989 | 0.000000 | 0.000000 | 0.013176 |
| Hard switch (primary) | 2874 | 2136 | 0.775587 | 0.058700 | 0.017428 | 0.051389 |
| Hard switch (secondary) | 2874 | 2136 | 0.545642 | 0.158497 | 0.074609 | 0.072977 |
| Smooth gate (primary) | 2874 | 2136 | 0.683974 | 0.203792 | 0.066930 | 0.058748 |
| Smooth gate (secondary) | 2874 | 2136 | 0.683974 | 0.203792 | 0.066930 | 0.058748 |
| Constant cold control | 2874 | 2136 | 0.510767 | 0.000000 | 0.000000 | 0.020213 |
| Shuffled cold control | 2874 | 2136 | 0.603978 | 0.119343 | 0.038335 | 0.043624 |
| Ablation: no BPR | 2874 | 2136 | 0.664117 | 0.188163 | 0.060925 | 0.054304 |
| Ablation: no popularity | 2874 | 2136 | 0.688475 | 0.162141 | 0.051644 | 0.053097 |
| Ablation: no calibration | 2874 | 2136 | 0.532853 | 0.213546 | 0.121198 | 0.111717 |
| Ablation: ingredients | 2874 | 2136 | 0.700448 | 0.232452 | 0.076435 | 0.061631 |
| Ablation: tags | 2874 | 2136 | 0.677694 | 0.214482 | 0.071142 | 0.059406 |
| Ablation: no content variation | 2874 | 2136 | 0.652229 | 0.000000 | 0.000000 | 0.028446 |
| Ablation: constant gate | 2874 | 2136 | 0.289818 | 0.000000 | 0.000000 | 0.014347 |

#### History 1

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 2418 | 1564 | 0.755976 | 0.555584 | 0.403663 | 0.369768 |
| BPR | 2418 | 1564 | 0.804438 | 0.551407 | 0.394313 | 0.360404 |
| Content TF-IDF | 2418 | 1564 | 0.588055 | 0.191773 | 0.098595 | 0.093138 |
| Fixed hybrid | 2418 | 1564 | 0.777938 | 0.562713 | 0.406911 | 0.371687 |
| Hard switch (primary) | 2418 | 1564 | 0.824702 | 0.564674 | 0.407739 | 0.374941 |
| Hard switch (secondary) | 2418 | 1564 | 0.807530 | 0.571707 | 0.403581 | 0.366085 |
| Smooth gate (primary) | 2418 | 1564 | 0.809214 | 0.561946 | 0.400140 | 0.365260 |
| Smooth gate (secondary) | 2418 | 1564 | 0.809214 | 0.561946 | 0.400140 | 0.365260 |
| Constant cold control | 2418 | 1564 | 0.803374 | 0.562266 | 0.406481 | 0.371912 |
| Shuffled cold control | 2418 | 1564 | 0.802476 | 0.552632 | 0.397016 | 0.363676 |
| Ablation: no BPR | 2418 | 1564 | 0.807517 | 0.562948 | 0.403632 | 0.369282 |
| Ablation: no popularity | 2418 | 1564 | 0.800903 | 0.550021 | 0.393021 | 0.359843 |
| Ablation: no calibration | 2418 | 1564 | 0.771456 | 0.528847 | 0.363321 | 0.326231 |
| Ablation: ingredients | 2418 | 1564 | 0.814150 | 0.558877 | 0.400558 | 0.366932 |
| Ablation: tags | 2418 | 1564 | 0.804930 | 0.562404 | 0.401618 | 0.366839 |
| Ablation: no content variation | 2418 | 1564 | 0.814648 | 0.557246 | 0.400860 | 0.367181 |
| Ablation: constant gate | 2418 | 1564 | 0.775625 | 0.534079 | 0.321893 | 0.273066 |

#### History 2-4

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 3381 | 1977 | 0.759505 | 0.566388 | 0.416653 | 0.383187 |
| BPR | 3381 | 1977 | 0.811921 | 0.557815 | 0.407085 | 0.375176 |
| Content TF-IDF | 3381 | 1977 | 0.627342 | 0.230147 | 0.122491 | 0.113042 |
| Fixed hybrid | 3381 | 1977 | 0.784255 | 0.568370 | 0.417918 | 0.384476 |
| Hard switch (primary) | 3381 | 1977 | 0.833222 | 0.575021 | 0.420161 | 0.388196 |
| Hard switch (secondary) | 3381 | 1977 | 0.815040 | 0.581647 | 0.420125 | 0.384728 |
| Smooth gate (primary) | 3381 | 1977 | 0.821759 | 0.586132 | 0.421459 | 0.385529 |
| Smooth gate (secondary) | 3381 | 1977 | 0.821759 | 0.586132 | 0.421459 | 0.385529 |
| Constant cold control | 3381 | 1977 | 0.811034 | 0.568622 | 0.417908 | 0.385077 |
| Shuffled cold control | 3381 | 1977 | 0.808992 | 0.572003 | 0.416721 | 0.383223 |
| Ablation: no BPR | 3381 | 1977 | 0.819154 | 0.584674 | 0.423654 | 0.388540 |
| Ablation: no popularity | 3381 | 1977 | 0.812604 | 0.566287 | 0.408398 | 0.375043 |
| Ablation: no calibration | 3381 | 1977 | 0.788923 | 0.554038 | 0.391051 | 0.354674 |
| Ablation: ingredients | 3381 | 1977 | 0.825078 | 0.584396 | 0.420771 | 0.385300 |
| Ablation: tags | 3381 | 1977 | 0.814305 | 0.578048 | 0.418615 | 0.383824 |
| Ablation: no content variation | 3381 | 1977 | 0.820043 | 0.566515 | 0.413237 | 0.380582 |
| Ablation: constant gate | 3381 | 1977 | 0.785922 | 0.549949 | 0.348060 | 0.301232 |

#### History 5-19

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 5964 | 2785 | 0.771650 | 0.576044 | 0.415691 | 0.379116 |
| BPR | 5964 | 2785 | 0.819445 | 0.572400 | 0.409577 | 0.373665 |
| Content TF-IDF | 5964 | 2785 | 0.656104 | 0.247397 | 0.127787 | 0.115800 |
| Fixed hybrid | 5964 | 2785 | 0.793500 | 0.580880 | 0.419788 | 0.383124 |
| Hard switch (primary) | 5964 | 2785 | 0.836297 | 0.583806 | 0.420567 | 0.385575 |
| Hard switch (secondary) | 5964 | 2785 | 0.818759 | 0.585966 | 0.416855 | 0.379018 |
| Smooth gate (primary) | 5964 | 2785 | 0.829941 | 0.593291 | 0.424184 | 0.386715 |
| Smooth gate (secondary) | 5964 | 2785 | 0.829941 | 0.593291 | 0.424184 | 0.386715 |
| Constant cold control | 5964 | 2785 | 0.817759 | 0.580862 | 0.419813 | 0.383790 |
| Shuffled cold control | 5964 | 2785 | 0.822194 | 0.585619 | 0.421715 | 0.385341 |
| Ablation: no BPR | 5964 | 2785 | 0.826506 | 0.594476 | 0.424511 | 0.386387 |
| Ablation: no popularity | 5964 | 2785 | 0.821618 | 0.582885 | 0.414845 | 0.377647 |
| Ablation: no calibration | 5964 | 2785 | 0.798872 | 0.567253 | 0.395560 | 0.355933 |
| Ablation: ingredients | 5964 | 2785 | 0.830921 | 0.598642 | 0.425167 | 0.386091 |
| Ablation: tags | 5964 | 2785 | 0.824235 | 0.591879 | 0.420466 | 0.381839 |
| Ablation: no content variation | 5964 | 2785 | 0.828056 | 0.576918 | 0.413361 | 0.377377 |
| Ablation: constant gate | 5964 | 2785 | 0.797769 | 0.574189 | 0.367146 | 0.317889 |

#### History 20+

| model | queries | users | AUC | HR@10 | NDCG@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| Decay popularity | 8550 | 2668 | 0.728914 | 0.525712 | 0.369086 | 0.334589 |
| BPR | 8550 | 2668 | 0.791633 | 0.513712 | 0.359614 | 0.327930 |
| Content TF-IDF | 8550 | 2668 | 0.660965 | 0.254998 | 0.131029 | 0.117652 |
| Fixed hybrid | 8550 | 2668 | 0.755375 | 0.530316 | 0.371082 | 0.335818 |
| Hard switch (primary) | 8550 | 2668 | 0.819040 | 0.537400 | 0.373244 | 0.340112 |
| Hard switch (secondary) | 8550 | 2668 | 0.795345 | 0.541692 | 0.372551 | 0.336136 |
| Smooth gate (primary) | 8550 | 2668 | 0.812807 | 0.552505 | 0.378957 | 0.341802 |
| Smooth gate (secondary) | 8550 | 2668 | 0.812807 | 0.552505 | 0.378957 | 0.341802 |
| Constant cold control | 8550 | 2668 | 0.790152 | 0.529941 | 0.370789 | 0.336476 |
| Shuffled cold control | 8550 | 2668 | 0.797910 | 0.538050 | 0.374069 | 0.339124 |
| Ablation: no BPR | 8550 | 2668 | 0.808533 | 0.549694 | 0.378705 | 0.342164 |
| Ablation: no popularity | 8550 | 2668 | 0.801617 | 0.532552 | 0.367805 | 0.333754 |
| Ablation: no calibration | 8550 | 2668 | 0.780584 | 0.524282 | 0.360011 | 0.324645 |
| Ablation: ingredients | 8550 | 2668 | 0.810529 | 0.549844 | 0.377678 | 0.340783 |
| Ablation: tags | 8550 | 2668 | 0.811746 | 0.549394 | 0.378626 | 0.342478 |
| Ablation: no content variation | 8550 | 2668 | 0.804813 | 0.521945 | 0.365110 | 0.332983 |
| Ablation: constant gate | 8550 | 2668 | 0.764592 | 0.526337 | 0.334637 | 0.290861 |

**Phase 2 is complete:** implementation, frozen validation selection, development comparisons, targeted ablations, negative controls, paired uncertainty, fresh-kernel execution, and preservation checks. Independent confirmation remains future work; 2012 is untouched by model evaluation.

