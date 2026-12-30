# rag-support-forecast

Retrieval-augmented forecasting can improve LLM forecasts, but it is unclear
when and why retrieved evidence helps. On binary questions from
[ForecastBench](https://www.forecastbench.org/), this repo asks:

> **For each of six measures of an LLM's belief shift, computed from its
> forecast before (p) and after (q) reading retrieved evidence, does that
> measure tell which of its updates are justified?**

| sub-question | asks |
| --- | --- |
| **SQ1 Prediction** | How strongly is each measure associated with the realized Brier and log-loss improvement? |
| **SQ2 Justification** | Within one source, for shifts grouped by measure value: (A) does q beat p, and (B) were the moves the right size? |
| **SQ3 Decision** | On a source it has never seen, does "keep p in the measure groups where q did worse on the other sources" beat always using q? |

**Key terms.** Let Δ = q − p and let y be the outcome (1 or 0). For one
question, λᵢ = (y − p)/Δ is how much of the move held up. Since y is 1 or 0,
it is 1 or more if the move pointed the way things went and below 0 if not.
For a group of moves, λ̂ (Brier) and c\*
(log loss) are the one scale that, applied to all its moves, would have
scored best: 1 = right size, < 1 = too large, > 1 = too small. The group's
**share** is the improvement its moves brought, divided by the improvement
they would have brought at that best scale. It is 100% when the moves were the
right size, falls when they were too large or too small, and is 0% when they
did not help. This repo calls one group's moves *better justified* than
another's when their share is higher.

A question's improvement is (size of the move) × (λᵢ − break-even), with size
2Δ² for Brier and Δ·Δlogit for log loss. So any measure that grows with move
size correlates with improvement (SQ1) even when big moves are no better
justified. SQ2 and SQ3 take the size out.

## Hypothesis (draft)

**H: for at least one of the six measures, moves with large values and moves
with small values capture different shares of the best possible improvement,
when Haiku's and Opus's moves are put together.**

For each measure, the moves of each model (Haiku 4.5 and Opus 4.5) are ranked
within their source and cut into 4 groups. Then two comparisons each split both
models' moves into a large side and a small side:

- **Top quarter:** group 4 vs groups 1 to 3
- **Top half:** groups 3 and 4 vs groups 1 and 2

The gap is share(large side) − share(small side). A side is *clearly ahead* in
a comparison only if, for both Brier and log loss, the gap's whole 98% bootstrap
interval favors that side, and so does the gap within each model's own moves.

H holds if one side is clearly ahead in at least one comparison of at least one
measure. Either side may be the one ahead, and H does not predict which. Each
measure then gets its own answer to the main question: large values mark the
better justified moves, small values do, or there is no clear difference.

Luck has 12 chances (six measures, two comparisons each), so the intervals are
98% instead of 95%. In simulated tests without any difference, H then holds in
about 5% of them at most. No test compares the measures, so the answers are not
a ranking. Everything else (q vs p overall, SQ1, SQ2 per group, SQ3) is an
estimate with its interval. [DETAILS.md](DETAILS.md#hypothesis-h) gives the
reasons and the power checks.

H took this form on 2026-12-29, after the exploration run, so only the test run
can test it ([earlier forms](DETAILS.md#earlier-forms-of-h)).

## Stages

1. **Pilot** (done): 100 of the 348 questions. It shaped H, so it cannot test H.
2. **Exploration run** (done): 297 questions from two later dates, outcomes
   looked at, to recheck the pilot patterns and the power numbers. H took its
   current form after this run, so it cannot test H either.
3. **Preregistration**: fixes H, the rule for when it holds and the number of
   test dates before any test outcome is seen. It also specifies how to identify
   questions whose answers were already public at the freeze and whether
   to include them in the test sample.
4. **Test run**: the new dates, analyzed once as preregistered.

## Pilot results (exploratory)

100 of the 348 questions (random, seed 0, 8 sources), of which 81 moved. Mean
Brier fell from 0.187 to 0.165 (improvement +0.022 [−0.005, +0.071]) and log
loss from 0.537 to 0.477 (+0.059 [−0.006, +0.177]). q beat p on 31 of the
100. Cells are estimate [95% CI].

**H's comparisons on the pilot** (the large side's share vs the small side's in
%, then the gap in points [98% CI], rounded after subtracting)

| measure | top quarter, Brier | top quarter, log loss | top half, Brier | top half, log loss |
| --- | --- | --- | --- | --- |
| Δ² | 97 vs 0, +97 [−99, +100] | 97 vs 0, +97 [−83, +100] | 96 vs 0, +96 [−60, +100] | 97 vs 0, +97 [−20, +100] |
| KL | 98 vs 0, +98 [−84, +100] | 98 vs 0, +98 [−42, +100] | 98 vs 0, +98 [−17, +100] | 98 vs 0, +98 [−3, +100] |
| UR_B | 100 vs 25, +75 [−97, +100] | 100 vs 0, +100 [−54, +100] | 100 vs 0, +100 [−12, +100] | 100 vs 0, +100 [−9, +100] |
| UR_L | 100 vs 28, +72 [−97, +100] | 100 vs 0, +100 [−55, +100] | 100 vs 0, +100 [−11, +100] | 100 vs 0, +100 [−8, +100] |
| \|Z\| | 98 vs 0, +98 [−99, +100] | 99 vs 0, +99 [−67, +100] | 97 vs 0, +97 [−69, +100] | 97 vs 0, +97 [−32, +100] |
| \|KO\| | 100 vs 0, +100 [−66, +100] | 100 vs 0, +100 [−40, +100] | 98 vs 0, +98 [−28, +100] | 97 vs 0, +97 [−26, +100] |

Every large side captured at least 96% of the best possible improvement, and no
small side more than 28%. But every interval includes 0, so no side is clearly
ahead for any measure. On a run this small, chance alone already favors the
large side ([why](DETAILS.md#why-h-has-this-form)). H itself needs both models'
moves, and the pilot used only Haiku.

- **SQ1:** the size measures (Δ², KL, |Z|, |KO|) have Pearson +0.48 to +0.86,
  carried by about five large moves, but Spearman near 0. UR_B and UR_L are
  +0.39 to +0.49 on both.
- **SQ2:** every top group was about the right size (λ̂ 0.85 to 1.02, c\*
  0.81 to 1.05), and for five measures group 3 looks like group 4.
- **SQ3:** no "keep p" rule is distinguishable from always using q.

**Caveats.** The pilot's original test (Spearman of |Z| with Brier
improvement) fell from 0.21 to 0.05 when only the prompts changed, and all
other analyses were added after that. All forecasts are as of 2025-10-16, and
the 67 dataset questions were decided by just 5 shared events, so the
intervals have only 5 such events to resample. Full tables and limits are in
[DETAILS.md](DETAILS.md#pilot-results).

## Exploration results (exploratory)

297 questions from the 2026-03-15 set (232) and the 2026-10-11 set (65)
([how they were drawn](data/exploration/README.md)), forecast by Haiku 4.5
and by Opus 4.5 from the same evidence. H's
[first form](DETAILS.md#earlier-forms-of-h) was written down before this run,
its current form after it. Cells are estimate [95% CI].

| | Haiku 4.5 | Opus 4.5 |
| --- | --- | --- |
| forecasts that moved | 243 of 297 | 224 of 297 |
| q beat p | 131 of 297 | 134 of 297 |
| mean Brier of p | 0.194 | 0.189 |
| mean Brier of q | 0.186 | 0.177 |
| Brier improvement | +0.007 [−0.015, +0.032] | +0.012 [−0.006, +0.030] |
| log loss improvement | +0.035 [−0.060, +0.162] | +0.026 [−0.023, +0.075] |

**H on the exploration** (both models' moves together, cells as in the pilot
table)

| measure | top quarter, Brier | top quarter, log loss | top half, Brier | top half, log loss |
| --- | --- | --- | --- | --- |
| Δ² | 0 vs 96, −96 [−100, +6] | 12 vs 100, −88 [−100, +72] | 56 vs 96, −40 [−100, +25] | 64 vs 100, −36 [−100, +51] |
| KL | 0 vs 97, −97 [−100, +5] | 7 vs 98, −92 [−100, +23] | 48 vs 90, −42 [−100, +25] | 58 vs 94, −37 [−100, +26] |
| UR_B | 90 vs 53, +37 [−98, +100] | 9 vs 82, −73 [−100, +96] | 80 vs 52, +28 [−96, +100] | 15 vs 89, −74 [−100, +97] |
| UR_L | 65 vs 69, −5 [−99, +100] | 0 vs 88, −88 [−100, +91] | 82 vs 49, +32 [−97, +100] | 21 vs 88, −66 [−100, +98] |
| \|Z\| | 49 vs 85, −36 [−100, +89] | 66 vs 80, −14 [−100, +95] | 57 vs 99, −42 [−100, +94] | 68 vs 88, −20 [−100, +98] |
| \|KO\| | 0 vs 100, −100 [−100, +36] | 24 vs 100, −76 [−100, +58] | 44 vs 97, −53 [−100, +72] | 56 vs 97, −42 [−100, +78] |

H does not hold on this run: every interval includes 0, so no side is clearly
ahead for any measure. Unlike on the pilot, the small side leads in 21 of the
24 gaps, so its moves were usually closer to the right size. But a run this
small would miss most real differences
([power](DETAILS.md#power-and-test-size)). Leaving out the 74 questions whose
answer may have been public at the freeze, again no side is clearly ahead
([DETAILS.md](DETAILS.md#exploration-results)).

- **SQ1:** the size measures' Pearson is near 0 (−0.12 to +0.21, except
  +0.71 for Haiku's KL under log loss, which one question carries), and
  their Spearman is +0.10 to +0.27. UR_B and UR_L keep a positive Spearman
  (+0.32 to +0.39, every interval above 0), but their Pearson is −0.25 to
  +0.01.
- **SQ2:** every top group's moves were too large (λ̂ 0.38 to 0.80, c\* 0.30
  to 0.69), where the pilot's were about the right size.
- **SQ3:** again no "keep p" rule is distinguishable from always using q.

**Caveats.** Two answers stand out. Haiku gave Cooper Flagg winning the NBA
Rookie of the Year award for the 2025 to 2026 season a prior of exactly 0,
because it thought he had been drafted in 2024. He won, and since r is
clipped at 1e-6 (Method step 5), this one question carries Haiku's log loss
result: without it, the mean improvement is −0.011. Opus moved Arizona's
chance of winning the 2026 NCAA tournament from 0.07 to 0 after the AskNews
text of an article dated January 2026 gave the 2025 tournament's results
with 2026 dates. A date check cannot catch that. The forecasts are as of two
dates (2026-03-06 and 2026-10-09), and the 135 dataset questions were
decided by only 10 shared events.

## Method

1. **Questions:** binary questions from ForecastBench's question and
   resolution sets, one row per `(id, source)` on each date. The pilot draws
   from the 348 dated 2025-10-26, and the exploration uses the 297 in
   `data/exploration/questions.csv` (sets dated 2026-03-15 and 2026-10-11).
2. **Prior p:** `claude-haiku-4-5-20251001` at temperature 0, from the
   question, resolution criteria and background, as of `freeze_datetime`.
   Anthropic reports a July 2025 training-data cutoff for this model. The
   exploration also uses `claude-opus-4-5-20251101` (August 2025 cutoff) as
   a second model, for both p and q.
3. **Evidence:** the top 10 AskNews results from the 60 days before
   `freeze_datetime`. The audit verified that all 927 cached pilot articles,
   and all cached exploration articles, were dated on or before the freeze
   for their question.
4. **Posterior q:** the same model and date, with the evidence added.
5. **Scores:** Brier `(r − y)²` and log loss `−[y·log r + (1 − y)·log(1 − r)]`,
   with r clipped to `[1e-6, 1 − 1e-6]`. Improvement = score(p) − score(q).
6. **Measures** from p and q:

   | key | formula | meaning |
   | --- | --- | --- |
   | `delta_sq` | Δ² | expected Brier gain is (2λ − 1)·Δ² if the truth is p + λΔ |
   | `kl` | KL(q‖p) | expected log-loss gain if the truth is q |
   | `ur_brier` | p(1 − p) − q(1 − q) | drop in each forecast's own expected Brier score (signed) |
   | `ur_log` | H(p) − H(q) | drop in entropy (signed) |
   | `abs_z` | \|Z\|, Z = Δ/(1 − p) if q ≥ p, else Δ/p | Crupi–Tentori confirmation |
   | `abs_ko` | \|Δ/(p + q − 2pq)\| | Kemeny–Oppenheim confirmation |

   Δ² ranks questions like the difference |q − p|, and |KO| like the log
   likelihood ratio |logit q − logit p|, so each pair gives the same results
   except SQ1's Pearson.
7. **SQ1:** Pearson and Spearman correlation of each measure with each
   improvement. All CIs are 95% percentile bootstrap intervals (98% for H,
   10,000 resamples) over **families**: dataset questions (acled, dbnomics,
   fred, wikipedia, yfinance) with the same source and resolution day share one
   deciding event, so they form one family. Each market question is its own.
8. **SQ2:** use the questions whose forecast moved (Δ ≠ 0). For each measure,
   rank them within their own source, cut each source into 4 groups
   (1 = lowest), and pool group g across sources, so every group has the same
   source mix. Per group: *achieved* = mean improvement (A), and λ̂ and c\* (B).
9. **H:** put both models' groups from step 8 together, compute the share of
   each side of the two comparisons under both scores, and take large minus
   small. Each gap gets a 98% family bootstrap interval, with the groups rebuilt
   in each resample. Both models' forecasts on a question stay in one family.
10. **SQ3:** hold out one source at a time. Mark group g "keep p" if its mean
    improvement on the other sources is below 0, and apply the marks to the
    held out source. D = mean score(always q) − score(rule), so D > 0 means
    the rule wins.

## Running the code

```bash
python -m venv .venv  # needs Python 3.11+
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env  # fill in ANTHROPIC_API_KEY and ASKNEWS_API_KEY
python scripts/run_experiment.py --question-sets 2025-10-26 --max-questions 5  # smoke test; --help lists all flags
python scripts/analyze_results.py data/results/run_<timestamp>.csv  # one model, writes run_<timestamp>_summary.json (~15 min)
python scripts/analyze_results.py data/results/run_<haiku>.csv data/results/run_<opus>.csv  # H, writes run_<haiku>_both_models_summary.json (~5 min)
python scripts/audit_leakage.py  # offline: flag cached evidence dated after each freeze
pytest -q
```

`run_experiment.py --random --seed N` samples questions, and
`--resume-from <csv>` adds questions to an earlier run. To keep the pilot out
of the SQ3 test, pass `--train-only data/results/run_20260914T104832Z.csv` to
the analysis. LLM and AskNews calls are cached under `data/cache/`, so reruns
are free. The AskNews cache is not in this repo, because AskNews's terms do not
allow sharing its results.

Each run writes `run_<timestamp>.csv` (one row per question, `p_h` = p,
`p_he` = q, with reasoning) and `run_<timestamp>.meta.json` (seed, flags,
model, retrieval settings, selected and failed questions). The analysis writes
`run_<timestamp>_summary.json` (`correlations` SQ1, `all_moved` all moves
pooled, `warrant` SQ2, `decision` SQ3, `hypothesis` H's check on that model
alone, `ci_method`). `data/archive/` keeps the July
2026 runs made with earlier prompts. The code is in `src/rag_forecast/` (data,
retrieval, prompts, forecasting, pipeline, metrics, audit, cache, rate_limiter,
config).

## References

Full citations are in [REFERENCES.md](REFERENCES.md). Data and tools:
[ForecastBench](https://www.forecastbench.org/),
[its datasets](https://github.com/forecastingresearch/forecastbench-datasets),
[AskNews Python SDK](https://github.com/emergentmethods/asknews-python-sdk).

## License

The code and docs are under the [MIT License](LICENSE). Everything in
`data/` is under [CC BY-SA 4.0](data/LICENSE), because it holds or builds on
ForecastBench's question sets, which the Forecasting Research Institute
shares under that license. [data/LICENSE](data/LICENSE) says which files
come from ForecastBench.

## Acknowledgments

This work was supported by a Cosmos × FIRE Grant (AI × Truth-Seeking round)
from the Cosmos Institute and the Foundation for Individual Rights and
Expression.
