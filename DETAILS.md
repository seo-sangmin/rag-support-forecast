# Reasons for H, method detail and result tables

The [README](README.md) gives the question, the draft hypothesis H and a
summary of the pilot and the exploration run. This file gives the detail
behind them, in five parts:

1. [Hypothesis H](#hypothesis-h): what H tests, why it has this form, how the
   six measures are handled, power, and what is only estimated.
2. [Method detail](#method-detail-by-readme-step): finer points of the
   README's [Method](README.md#method) steps, in step order.
3. [Pilot results](#pilot-results): the full tables and the limits.
4. [Exploration results](#exploration-results): the full tables for both
   models, H's comparisons without the questions that may have been settled
   and for each model alone, all moves pooled, and notes on two odd answers.
5. [Earlier forms of H](#earlier-forms-of-h): what H compared until
   2026-12-29, why that changed, and the tables of its first form.

Terms such as λᵢ, λ̂, c\* and share are defined in the README's key terms.

## Hypothesis H

H was drafted after the pilot and before the exploration run. After that run it
changed twice: on 2026-12-28 from comparing λ̂ and c\* to comparing shares, and
on 2026-12-29 to its current form (see
[Earlier forms of H](#earlier-forms-of-h)). It is not preregistered yet (see
[Stages](README.md#stages)).

### What H tests

**Sides.** For each measure, each model's moves are cut into 4 groups within
each source ([Method](README.md#method) step 8), and group 4 holds the largest
values. Two comparisons then split both models' moves into two sides:

| comparison | large side | small side |
| --- | --- | --- |
| top quarter | group 4 | groups 1 to 3 |
| top half | groups 3 and 4 | groups 1 and 2 |

Each side is pooled: its share is computed over all its moves at once.

**Shares.** A side's share is the improvement its moves brought, divided by
the improvement they would have brought with every move scaled by λ̂ (Brier) or
c\* (log loss). For Brier, λ̂ alone decides the share:

| λ̂ | how large the moves were | share |
| --- | --- | --- |
| ½ or less | at least twice the right size, or the wrong way | 0% |
| ⅔ | one and a half times the right size | 75% |
| 1 | the right size | 100% |
| 2 | half the right size | 75% |
| 5 | a fifth of the right size | 36% |

**When a side is clearly ahead.** A gap is the large side's share minus the
small side's, so it favors the large side when it is above 0 and the small side
when it is below 0. Each comparison is checked like this:

1. Compute the gap for Brier and for log loss, and give each a 98% interval
   from the family bootstrap.
2. Compute the same two gaps from each model's moves alone, without intervals.
3. One side is *clearly ahead* only if everything favors it: both whole
   intervals, and both gaps of each model.

**When H holds.** H holds if one side is clearly ahead in at least one of the
12 comparisons (two for each of six measures). Each measure then gets one of
three answers:

- **Large values mark the better justified moves:** the large side is clearly
  ahead in at least one of the measure's two comparisons.
- **Small values do:** the small side is.
- **No clear difference:** neither side is, in either comparison.

If a measure's two comparisons favor opposite sides, both are reported.

A side whose moves did not help has a share of 0%. So when neither side's moves
helped, neither side is ahead, and a side can be clearly ahead only if its own
moves did help. This holds inside every bootstrap resample too.

### Why H has this form

**Why the hypothesis is about gaps.**

1. Suppose q were right on average: the chance that y = 1 equals q, whatever
   p and q are.
2. Then every group would have λ = 1 and c\* = 1, so a share of 100%.
3. So q would beat p in every group and overall, and every group's moves
   would be the right size.
4. Yet every gap would be 0, since the two sides would not differ.

So "q beats p" and "the moves were the right size" can hold even for a
measure that picks out nothing. Only the gaps tell measures that pick out
justified moves from measures that do not. That is why H is the only
hypothesis, and everything else is an
[estimate](#estimates-without-a-pass-rule).

**Why the gaps compare shares**, not λ̂ and c\* themselves.

1. λ̂ is the average of λᵢ weighted by Δ², since Δ(y − p) = Δ²·λᵢ.
2. Each question's Brier improvement is 2Δ² × (λᵢ − ½) = Δ²·(2λᵢ − 1).
   Adding these over a group and using step 1 gives a total of
   ΣΔ² × (2λ̂ − 1).
3. With every move scaled by λ̂, the total would have been ΣΔ² × λ̂². No other
   single scale does better.
4. So a higher λ̂ means more improvement, but also that more was possible. The
   share divides the first by the second, which gives (2λ̂ − 1)/λ̂². The size of
   the moves (ΣΔ²) cancels out, and the share is highest at λ̂ = 1.
5. For example, two groups both move from 30% to 50%. In the first, the event
   happens 50% of the time, so λ̂ = 1. In the second it happens 90% of the time,
   so λ̂ = 3. The second group improves more, but its moves were only a third of
   the right size, so its share is 56%, against 100% for the first.
6. c\* plays the same role for log loss, where the share has no such short
   formula.

λ̂ and c\* themselves are still reported, as estimates.

**Why a share is never below 0%.**

1. When moves make the score worse, the improvement is negative. Divided by
   the best possible one, it has no lower limit: it falls without end as λ̂
   gets close to 0.
2. So with negative shares, a side whose moves hurt could be ahead, just
   because the other side's moves hurt more.
3. With 0%, all moves that did not help count as equally unjustified. The price
   is that H cannot tell moves that hurt a little from moves that hurt a lot.

**Chance lowers an estimated share.** A share is highest at λ̂ = 1. So when
luck pushes λ̂ away from 1, in either direction, the estimated share falls. It
falls most on the side with the noisier λ̂. For Δ², KL, |Z| and |KO| that is
the small side, because its moves are small. Suppose the moves in every group
were the right size, so that both sides deserve 100%. The average estimated
Brier shares of these four measures would still differ (4,000 simulated sets of
outcomes per run):

| run | questions | top quarter vs the rest | top half vs the low half |
| --- | --- | --- | --- |
| Pilot (Haiku) | 100 | 96% vs 63 to 71% | 96% vs 47 to 57% |
| Exploration (both models) | 297 | 98% vs 93 to 95% | 99% vs 79 to 85% |
| Simulated test (both models) | 2,916 | 100% vs 99 to 100% | 100% vs 98 to 99% |

So on a small run, chance alone can put the large side ahead, and a gap should
be read only with its interval. The rule for H is not fooled: with λ = 1 for
all moves, H holds in none of 1,000 simulated tests with 297 questions.

**Why two comparisons.**

1. The halves are the default line between large and small values, because they
   split each source at its median. They were fixed before the exploration run,
   but after the pilot, where λ̂ and c\* drop between groups 2 and 3 for five
   measures ([SQ2 table](#sq2-justification-by-group)).
2. On the exploration, the line fell elsewhere. For Δ², with both models' moves
   together, λ̂ is 1.03, 1.30, 1.22 and 0.44 in groups 1 to 4. So the moves in
   the first three groups were about the right size or a little too small, and
   only the top quarter's were far too large.
3. The top half mixes groups 3 and 4, which blurs such a pattern. The top
   quarter blurs a pattern that starts at the median, because group 3 then sits
   on the wrong side.
4. So H uses both. In simulated tests with 2,916 questions, the top quarter
   alone would find pattern B (see the [power table](#power-and-test-size)) in
   14 to 59% of the tests, and the top half alone would find pattern C in 62 to
   79%. Both together find them in 51 to 95% and 85 to 99%. This gives luck
   more chances, and the 98% intervals make up for it (see
   [Testing six measures](#testing-six-measures)).

**Why both models' moves are put together.**

1. The main question is about LLM updates in general, not about one model. So H
   asks for a difference that both models share.
2. More moves make each side's share steadier, so a real difference is easier
   to find.
3. A side's λ̂ is then the average of the two models' λ̂, weighted by their
   movement (ΣΔ²). For example, over all moves of the exploration, Haiku's λ̂
   is 0.59 and Opus's is 0.71. Haiku holds 60% of the movement, so together λ̂
   is 0.64.
4. The groups are still built within each model. Otherwise the model with the
   larger moves would fill the large side, and H would compare models instead
   of values.
5. Both models forecast the same questions, so one outcome decides both of
   their moves. That is why both stay in one family: the bootstrap then counts
   them as one piece of luck, not two.

**Why each model must also point the same way.** Without this rule, one model
could carry a result that the other contradicts. No interval is asked of a
single model, because its gap is noisier. Two models from one company are still
a narrow sample, so H says nothing about other LLMs.

**Why no direction is predicted.** A measure tells justified updates apart
whether its large values or its small values mark them, so either result would
answer the main question. The runs so far disagree, too. On the pilot the large
side was ahead in all 24 gaps, and on the exploration the small side was ahead
in 21 of 24, all without a clear difference.

**What was chosen when.** The exploration's outcomes had been seen before most
of this was chosen, so only the test run can test H:

| part of H | chosen |
| --- | --- |
| the halves, both scores must agree | after the pilot, before the exploration run |
| shares instead of λ̂ and c\* | 2026-12-28, after the exploration run |
| the top quarter, both models together, either direction, at least one of six measures, 98% intervals | 2026-12-29, after the exploration run |

### Testing six measures

- **Luck gets 12 chances.** H claims a difference for at least one measure, so
  luck in any of the 12 comparisons would be enough to make it hold.
- **The intervals are stricter to make up for it.** With the usual 95%
  intervals, luck would make H hold in up to 12% of simulated tests without any
  difference (2,916 questions, 4,000 tests per case). With 98% it is at most
  4.9%.
- **Asking for more never adds luck.** Both scores and both models must agree.
  Each of these conditions can only make H hold less often.
- **Each measure's own answer.** The same intervals protect it too: any one
  measure shows a clear difference by luck in at most 1.9% of those tests.
- **Shared patterns.** Related measures rank the moves in similar ways, so a
  difference that follows one measure often shows up in others too. A clear
  difference for a measure does not show that this measure is its source.
- **Not a ranking.** No test compares the measures with each other (for
  example, whether |Z| picks better moves than plain move size Δ²). So a clear
  difference for one measure and none for another does not show that the first
  is better.

### Power and test size

*Power* is the chance that H holds when one measure really does tell better
justified moves apart. `scripts/h_power.py` estimates it with simulated tests.

**Four patterns.** In each, the values of one measure split both models' moves
into two sides with a different true λ (the Brier share is in brackets):

| pattern | comparison | large side | small side |
| --- | --- | --- | --- |
| A | top half | λ = 1 (100%) | λ = 0 (0%) |
| B | top half | λ = 1 (100%) | λ = 0.586 (50%) |
| C | top quarter | λ = 0.5 (0%) | λ = 0.85 (97%) |
| D | top quarter | λ = 0.6 (56%) | λ = 0.8 (94%) |

- **A is the case that matters.** The large side's moves are the right size.
  The small side's moves carry no information, since keeping none of them would
  score best. This case was fixed after the pilot and before the exploration
  run, so no exploration outcome shaped it.
- **B to D were added after the exploration run.** B is a weaker form of A. C
  looks like the exploration's top quarter for Δ² (0 vs 96 under Brier), and D
  is a weaker form of C.

**How a test is simulated:**

1. Take both models' forecasts p and q from the exploration run, and copy its
   162 market and 135 dataset questions until the test has the wanted size.
   Each copy has its own events.
2. Give every question a chance that y = 1, the same for both models. The
   chances are chosen so that each side has exactly its true λ in each model,
   while staying as close as possible to the models' average of p + λ(q − p).
3. Draw every outcome from its chance. The outcomes of one dataset family are
   assumed to be correlated at 0.3.
4. Check H as on real data: resample the families, rebuild the groups, and look
   for a side that is clearly ahead, for all six measures.
5. Repeat this for 1,000 tests. The power is the percent of them in which H
   holds.

**Power (%).** Each column names the measure whose values carry the pattern:

| pattern | questions | Δ² | KL | UR_B | UR_L | \|Z\| | \|KO\| |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 1,458 | 97 | 95 | 100 | 100 | 100 | 100 |
| A | 2,916 | 100 | 100 | 100 | 100 | 100 | 100 |
| A | 3,996 | 100 | 100 | 100 | 100 | 100 | 100 |
| B | 1,458 | 18 | 17 | 52 | 53 | 34 | 30 |
| B | 2,916 | 53 | 51 | 93 | 95 | 76 | 71 |
| B | 3,996 | 58 | 56 | 96 | 96 | 80 | 71 |
| C | 1,458 | 47 | 44 | 73 | 79 | 61 | 52 |
| C | 2,916 | 87 | 85 | 97 | 99 | 96 | 89 |
| C | 3,996 | 92 | 90 | 99 | 99 | 99 | 94 |
| D | 1,458 | 19 | 20 | 28 | 32 | 27 | 22 |
| D | 2,916 | 49 | 49 | 59 | 64 | 61 | 54 |
| D | 3,996 | 58 | 56 | 68 | 75 | 74 | 65 |

- **A** is found almost always, even with half the planned questions (95 to
  100% at 1,458).
- **B and C** need the planned size. At 2,916 questions, H holds in 51 to 95%
  (B) and 85 to 99% (C) of the tests. **D** is found in only 49 to 64%.
- **More dataset questions help mostly with D.** The step from 2,916 to 3,996
  adds only dataset questions, since new market questions run out at about
  1,300. It adds about 8 to 13 points for D and at most 5 for B and C. Here
  each copy has its own events. In the real test, more questions per source and
  date would share events, so they would add less.
- **The exploration run was too small to find B to D.** With 297 questions, H
  holds in at most 7% of the tests with these patterns. So finding no clear
  difference there says little.
- **One measure's answer is harder to get than H.** H can also hold through a
  related measure. With C carried by Δ², for example, H holds in 87% of the
  tests at 2,916 questions, and Δ² itself has a clear difference in 77%.
  With D, these are 49% and 19%.

**Luck (%).** Here every group of every measure has the same true λ within a
model, so there is no difference to find, and H holds only by luck:

| true λ, Haiku and Opus | 1,458 questions | 2,916 questions | 3,996 questions |
| --- | --- | --- | --- |
| 1 and 1 | 0.7 | 0.4 | 1.0 |
| 0.8 and 0.8 | 2.4 | 5.1 | 4.1 |
| 0.7 and 0.7 | 4.0 | 4.9 | 4.7 |
| 0.6 and 0.6 | 2.5 | 3.8 | 4.0 |
| 0.5 and 0.9 | 2.8 | 3.8 | 3.5 |

So luck stays at about 5% or below. With 4,000 instead of 1,000 tests per case,
the highest value at 2,916 questions is 4.9%, for λ = 0.7 in both models.

**Assumptions.** The tables describe a test whose questions and moves look like
the exploration's. The correlation of 0.3 matters little: with 0 or 0.6
instead, no number at 2,916 questions changes by more than 3 points, because
dataset questions hold only about 15% of the movement (ΣΔ²).

**Not fixed yet: the test size.** The preregistration fixes it as a number of
test dates (see the
[planned test](data/exploration/README.md#what-it-decides-before-the-preregistration)).
To make these tables from the two models' runs:

```bash
python scripts/h_power.py data/results/run_<haiku>.csv data/results/run_<opus>.csv  # 2,916 questions, 3 to 5 min
```

`--copies` sets how often the market and the dataset questions are copied: 4 6
for 1,458 questions, 8 12 (the default) for 2,916 and 8 20 for 3,996.

### Estimates without a pass rule

Everything else is reported as an estimate with its 95% interval:

- **Baseline:** does q beat p over all questions?
- **All moves pooled:** λ̂ and c\* over every moved forecast (were the moves
  the right size overall?).
- **SQ2 for each group:** *achieved*, λ̂ and c\* (does q beat p, and was the
  move the right size?).
- **SQ1 correlations**, because they mix move size with how much of the
  move held up (see the README's key terms).
- **SQ3 D**, because even the best rule's gain is too small to detect:
  1. The best single set of "keep p" marks, chosen knowing the outcomes,
     would gain only 0.003 to 0.013 Brier per moved question on the pilot
     (depending on the measure).
  2. The smallest D two test dates could detect is 0.012 to 0.017.
  3. So even that best gain is at or below what a test could detect.

The baseline and SQ2 per group can hold even for a measure that picks out
nothing (see [Why H has this form](#why-h-has-this-form)), so they describe
the moves rather than test the measures.

## Method detail, by README step

### Step 2: prior p

- **Model cutoff.** Anthropic reports a July 2025 training-data cutoff for
  `claude-haiku-4-5-20251001` and released the snapshot on October 15, 2025,
  before every question's freeze. Outcomes that first became knowable after
  release could not have been in its training data. A market can resolve
  months after the underlying event. If the result was public before
  release, the freeze and market resolution dates alone cannot tell us
  whether the model saw it during training.
  [Anthropic's model specifications](https://platform.claude.com/docs/en/models/haiku-4-5/overview#specifications).
  The exploration's second model, `claude-opus-4-5-20251101`, has an August
  2025 training-data cutoff and was released on November 24, 2025, before
  both exploration freezes (2026-03-06 and 2026-10-09)
  ([its specifications](https://platform.claude.com/docs/en/models/opus-4-5/overview#specifications)).
- **Temperature 0** maximizes reproducibility, and relies on decode time
  reasoning rather than ensembling samples.

### Step 3: evidence

- **Evidence cutoff.** The AskNews search window ends at each question's
  `freeze_datetime` (not the resolution date), so no article dated after
  the freeze is retrieved.
- **Leakage audit.** `scripts/audit_leakage.py` checks offline that this held
  for the cached evidence. It fails closed: an article whose `published_date`
  is missing or unreadable makes the audit fail instead of being skipped.
  Rerun on 2026-10-18 over the 927 cached articles for the pilot's 100
  questions (the other 248 have no cached evidence yet), it found none
  published after the freeze and none with unverifiable dates
  (`data/results/leakage_20261018T135507Z.json`). The exploration's audits
  found none either: `leakage_20261120T033022Z.json` for the 2026-03-15 set
  (232 questions) and `leakage_20261120T033043Z.json` for the 2026-10-11 set
  (65 questions).
- **What a date check can't catch.** An article published before the freeze
  can report an event that has already happened. The San Diego FC question
  in the [pilot](#pilot-results) is one example. Even when the outcome is
  still uncertain at the freeze, the audit has three limits.
  1. An article with a wrong `published_date`, or edited after that date,
     still passes.
  2. The model reads AskNews's summary of each article, and the cache does
     not record when AskNews wrote it.
  3. The search runs long after the freeze (July 2026 for the pilot), so
     the ranking in use then picks the top 10 articles. It may favor
     articles that later turned out to matter.
- **Why a leak matters for H.** Leaked news would mostly cause large moves
  almost all the way to the outcome. For the size measures, such moves land on
  the large side, and each is close to the right size (λᵢ just above 1). So a
  leak could put the large side ahead without any skill of the measure.
- **Lookback:** 60 days before `freeze_datetime`, for recent reporting
  without flooding the LLM with stale context.

### Step 6: measures

**Matching measures.** Two pairs of measures rank questions the same way:

1. Δ² ranks questions exactly like |q − p|, the size of the difference
   measure, because squaring keeps the order of sizes.
2. |KO| ranks questions exactly like |logit q − logit p|, the size of the log
   likelihood ratio that p and q imply, because
   KO = tanh((logit q − logit p)/2) and tanh keeps order.
3. The groups, SQ1's Spearman, SQ2, SQ3 and H use only these ranks, so each
   pair gives the same results there. Only SQ1's Pearson, which uses the
   values themselves, differs.

### Step 7: SQ1 and intervals

**Families.** One event, such as one week's stock market or one day's
weather, decides a dataset family together. So its questions are not
independent, and the bootstrap resamples the whole family at once. The
bootstrap uses seed 0.

### Step 8: SQ2

- **λ̂** = ΣΔ(y − p)/ΣΔ² is the single scale c that makes p + cΔ score best
  under Brier. Since Brier is a squared error, this is the least squares slope
  of y − p on Δ, with no intercept.
- **c\*** is the single scale c of each move in log odds,
  logit p + c·(logit q − logit p), that scores best under log loss. Scaling in
  log odds keeps every scaled forecast strictly between 0 and 1, so log loss
  stays finite and the search never stops at the edge of the probability
  range. The cost is that c\* measures size on a different scale than λ̂.
- **The c\* cap.** c\* is searched in [−50, 50]. A result at the cap is
  shown as > 50 (or < −50): the best scale lies beyond it. This happens, for
  example, when every move in the group pointed toward its outcome. Making
  the moves larger then always lowers log loss, so no finite scale is best.
  The other end works the same way (< −50: every move pointed away).
- **share** = *achieved* ÷ the gain at the best scale, that is, the gain the
  group would have had with every move scaled by λ̂ (Brier) or c\* (log loss).
  For Brier this works out to (2λ̂ − 1)/λ̂², which is 100% at λ̂ = 1. It is 0%
  when the moves did not help (achieved ≤ 0).
- **Per source.** λ̂ and c\* are also given per source, without a CI. A
  dataset source on one date is a single family, so every resample that
  includes it gives the same value.
- **Groups rebuilt in each resample.** Each resample ranks and groups its
  questions again, so the intervals include the uncertainty in which question
  lands in which group.

### Step 9: H

**Output.** `analyze_results.py` with the results CSVs of both models writes
only H's check, under `hypothesis` in the summary JSON. `holds` says whether H
holds. For each measure, `top_quarter` and `top_half` hold the two comparisons,
and `clearly_ahead` is `large`, `small` or null (no clear difference). For each
score (`brier_share`, `log_loss_share`) they give both sides' shares, the gap,
its 98% interval and the gap within each model, in the order of `runs`. The
counts `n`, `n_moved` and `n_dropped` then count forecasts, two per question.

With one CSV, the summary holds every other result, plus the same check on that
model alone. There, `brier` and `log_loss` also give the top half's and the low
half's λ̂ and c\* and their gap with a 95% interval, which H compared in its
[first form](#earlier-forms-of-h).

### Step 10: SQ3

**Intervals.** SQ3's CI reruns the whole procedure on each resample: it
chooses the "keep p" marks on the other sources and applies them to the held
out one. D is a mean over the tested questions.

## Pilot results

100 of the 348 questions (random, seed 0, 8 sources):
`data/results/run_20260914T104832Z.csv` and its `_summary.json`. 81 forecasts
moved. Cells are estimate [95% CI].

San Diego FC clinched a playoff berth on August 23, 2025. The question
froze on October 16, and ForecastBench records the YES resolution on
January 1, 2026. The retrieved articles reported the clinch, and the
forecast went from 0.35 to 0.99. The reported pilot includes this question.
As a sensitivity check, the mean Brier improvement was +0.0222 across all
100 questions and +0.0182 across the other 99.
[Club match report](https://www.sandiegofc.com/news/match-recap-san-diego-fc-clinches-playoff-berth-with-scoreless-draw-against-portland-timbers-at-snapdragon-stadium) ·
[Pilot forecasts](data/results/run_20260914T104832Z.csv).

### SQ1: correlation with the improvement

| measure | Brier: Pearson | Brier: Spearman | log loss: Pearson | log loss: Spearman |
| --- | --- | --- | --- | --- |
| Δ² | +0.82 [+0.56, +0.92] | −0.07 [−0.31, +0.34] | +0.86 [+0.60, +0.93] | −0.08 [−0.33, +0.33] |
| KL | +0.82 [+0.56, +0.91] | −0.05 [−0.28, +0.37] | +0.86 [+0.60, +0.94] | −0.07 [−0.31, +0.37] |
| UR_B | +0.40 [+0.17, +0.61] | +0.43 [+0.07, +0.77] | +0.42 [+0.20, +0.66] | +0.49 [+0.14, +0.80] |
| UR_L | +0.39 [+0.16, +0.60] | +0.42 [+0.07, +0.73] | +0.41 [+0.21, +0.65] | +0.48 [+0.15, +0.77] |
| \|Z\| | +0.54 [+0.29, +0.71] | +0.05 [−0.20, +0.44] | +0.58 [+0.37, +0.74] | +0.05 [−0.20, +0.45] |
| \|KO\| | +0.48 [+0.26, +0.68] | +0.04 [−0.16, +0.42] | +0.50 [+0.30, +0.69] | +0.01 [−0.20, +0.41] |

- Pearson uses the values, so a few large moves can carry it. Spearman uses
  only ranks, so every question counts the same.
- The size measures (Δ², KL, |Z|, |KO|) have a high Pearson that rests on
  about five large moves, and a Spearman near 0.
- The uncertainty reductions (UR_B, UR_L) are positive on both, almost
  entirely through questions that resolved NO.

### SQ2: justification by group

Each measure's 4 within source groups (1 = lowest, 4 = top). *achieved* is
the mean improvement, and *share* is defined under [Step 8](#step-8-sq2).

| measure | group | n | Brier achieved | λ̂ | log-loss achieved | c\* | share (Brier / log) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Δ² | 1 | 20 | −0.002 [−0.015, +0.005] | −1.02 [−8.91, +5.14] | −0.017 [−0.046, +0.007] | −2.00 [< −50, +1.24] | 0% / 0% |
| Δ² | 2 | 19 | −0.010 [−0.027, +0.037] | −0.98 [−3.40, +2.08] | −0.039 [−0.078, +0.094] | −0.07 [−9.89, +1.42] | 0% / 0% |
| Δ² | 3 | 19 | +0.005 [−0.040, +0.137] | +0.70 [−0.98, +2.31] | +0.028 [−0.086, +0.345] | +0.82 [−0.54, +2.58] | 81% / 96% |
| Δ² | 4 | 23 | +0.102 [−0.016, +0.255] | +0.85 [+0.41, +1.14] | +0.283 [−0.002, +0.635] | +0.81 [+0.46, +1.47] | 97% / 97% |
| KL | 1 | 15 | −0.002 [−0.023, +0.009] | −0.99 [−9.51, +8.90] | −0.012 [−0.062, +0.014] | −1.53 [< −50, +2.38] | 0% / 0% |
| KL | 2 | 23 | −0.021 [−0.046, +0.019] | −1.61 [−3.47, +1.19] | −0.059 [−0.110, +0.048] | −0.25 [−10.84, +0.96] | 0% / 0% |
| KL | 3 | 20 | +0.012 [−0.045, +0.135] | +1.05 [−1.36, +2.38] | +0.031 [−0.106, +0.333] | +0.86 [−1.18, +2.69] | 100% / 97% |
| KL | 4 | 23 | +0.109 [−0.001, +0.272] | +0.87 [+0.50, +1.17] | +0.298 [+0.036, +0.685] | +0.84 [+0.53, +1.64] | 98% / 98% |
| UR_B | 1 | 17 | −0.033 [−0.095, +0.056] | −0.36 [−1.28, +2.38] | −0.083 [−0.223, +0.148] | −0.49 [< −50, +1.63] | 0% / 0% |
| UR_B | 2 | 22 | −0.015 [−0.063, +0.077] | −0.48 [−2.21, +1.91] | −0.046 [−0.148, +0.182] | −0.89 [−7.88, +1.35] | 0% / 0% |
| UR_B | 3 | 17 | +0.058 [−0.037, +0.220] | +1.04 [−3.68, +1.75] | +0.131 [−0.085, +0.520] | +1.00 [−10.23, +2.62] | 100% / 100% |
| UR_B | 4 | 25 | +0.085 [−0.000, +0.217] | +0.96 [+0.49, +1.16] | +0.245 [+0.034, +0.566] | +1.01 [+0.54, +1.97] | 100% / 100% |
| UR_L | 1 | 16 | +0.006 [−0.062, +0.072] | +0.89 [−1.58, +3.13] | −0.005 [−0.157, +0.185] | +0.45 [< −50, +1.81] | 98% / 0% |
| UR_L | 2 | 22 | −0.047 [−0.102, +0.062] | −0.93 [−1.76, +1.18] | −0.112 [−0.230, +0.153] | −3.07 [−9.98, +1.17] | 0% / 0% |
| UR_L | 3 | 18 | +0.058 [−0.029, +0.217] | +1.07 [−2.75, +1.72] | +0.133 [−0.069, +0.513] | +1.06 [−4.90, +2.68] | 100% / 100% |
| UR_L | 4 | 25 | +0.084 [−0.000, +0.209] | +0.96 [+0.50, +1.14] | +0.243 [+0.033, +0.549] | +1.01 [+0.53, +1.97] | 100% / 100% |
| \|Z\| | 1 | 18 | −0.005 [−0.022, +0.014] | −1.69 [−7.34, +3.97] | −0.025 [−0.068, +0.028] | −4.88 [< −50, +1.39] | 0% / 0% |
| \|Z\| | 2 | 20 | −0.009 [−0.069, +0.059] | −0.17 [−3.04, +2.63] | −0.031 [−0.159, +0.146] | −0.20 [< −50, +1.71] | 0% / 0% |
| \|Z\| | 3 | 19 | +0.012 [−0.064, +0.187] | +0.71 [−1.11, +1.76] | +0.019 [−0.142, +0.434] | +0.65 [−2.06, +2.64] | 84% / 71% |
| \|Z\| | 4 | 24 | +0.094 [−0.006, +0.220] | +0.87 [+0.43, +1.11] | +0.277 [+0.026, +0.569] | +0.85 [+0.49, +1.58] | 98% / 99% |
| \|KO\| | 1 | 17 | −0.012 [−0.038, +0.004] | −1.27 [−6.02, +1.41] | −0.032 [−0.090, +0.006] | −1.50 [< −50, +0.82] | 0% / 0% |
| \|KO\| | 2 | 19 | −0.013 [−0.061, +0.065] | −0.14 [−3.19, +2.34] | −0.026 [−0.143, +0.168] | +0.02 [−14.22, +2.15] | 0% / 0% |
| \|KO\| | 3 | 21 | −0.022 [−0.065, +0.164] | −0.00 [−0.97, +1.97] | −0.057 [−0.149, +0.391] | −0.01 [−1.96, +2.25] | 0% / 0% |
| \|KO\| | 4 | 24 | +0.131 [+0.008, +0.241] | +1.02 [+0.57, +1.17] | +0.340 [+0.042, +0.608] | +1.05 [+0.53, +1.59] | 100% / 100% |

- **Top groups (4).** Every measure's top group was about the right size
  (λ̂ 0.85 to 1.02, c\* 0.81 to 1.05) and captured 97 to 100% of the
  available improvement under both scores.
- **Group 3.** For five measures, group 3 looks like group 4 (λ̂ 0.70 to
  1.07, c\* 0.65 to 1.06), and λ̂ and c\* drop between groups 2 and 3. |KO|
  is the exception: its group 3 has λ̂ and c\* near 0.
- **Groups 1 and 2.** They hold only 2 to 13% of the movement (ΣΔ²), so their
  intervals are too wide to tell how justified those moves were. Every
  group 1 c\* interval reaches the −50 cap, and so does |Z|'s group 2,
  because some resamples keep only moves that pointed away from their
  outcome.
- **By source.** λ̂ and c\* also differ by source, for example −1.33 and
  −1.05 for acled but +1.04 and +1.04 for polymarket (all sources are in the
  summary JSON). This is why groups are formed within sources.

### SQ3: "keep p" rule vs always q

One source held out at a time (D > 0 = rule wins).

| measure | Brier: D | log loss: D | keep p in groups (chosen from all data, Brier / log) |
| --- | --- | --- | --- |
| Δ² | +0.000 [−0.033, +0.011] | +0.004 [−0.073, +0.031] | 1, 2 / 1, 2 |
| KL | +0.001 [−0.030, +0.016] | +0.006 [−0.065, +0.042] | 1, 2 / 1, 2 |
| UR_B | +0.007 [−0.042, +0.024] | +0.030 [−0.094, +0.064] | 1, 2 / 1, 2 |
| UR_L | +0.010 [−0.041, +0.025] | +0.022 [−0.093, +0.063] | 2 / 1, 2 |
| \|Z\| | −0.001 [−0.039, +0.019] | +0.003 [−0.082, +0.052] | 1, 2 / 1, 2 |
| \|KO\| | +0.011 [−0.036, +0.023] | +0.021 [−0.085, +0.056] | 1, 2, 3 / 1, 2, 3 |

Every D interval includes 0, so no rule is distinguishable from always using
q.

### Limits

- **One forecast date.** Every forecast was made as of 2025-10-16. The 67
  questions from the five dataset sources all resolved on 2025-11-02, and
  each source was decided by one shared event. In the pilot, 12 of 13
  dbnomics stations warmed against a forecast near 0.37, and only 2 of 11
  yfinance stocks rose against about 0.51. This has two consequences, and
  more forecast dates would address both:
  1. The CIs resample families, and there are only 5 such shared events (5
     dataset families among 38). So how much the CIs vary is estimated from
     very few draws.
  2. Holding out a source (SQ3) tests whether a rule carries over to a new
     source, not to another period with different shared events.
- **Market questions about one event** (for example three Spotify top artist
  questions) are still treated as separate families, which makes the
  intervals slightly too narrow. There are only a few such groups.
- **Question mix.** Results describe ForecastBench's mix of questions and
  may not carry over to other kinds. Ranking within each source (Method
  step 8) gives every group the same source mix, which protects comparisons
  inside the sample but says nothing about other questions. Two features
  stand out:
  1. 245 of the 348 questions (70%) come from the five dataset sources,
     whose questions follow a few fixed templates, such as whether a
     weather station will be warmer on one date than on another.
  2. Only questions resolved to 0 or 1 are kept. In the resolution set used
     here, that dropped 143 of the 246 market questions, mostly long ones
     (median close date 2030). The kept ones had a median market forecast
     of 0.036 at the freeze and the dropped ones 0.35, so the kept market
     questions are mostly short ones the crowd already saw as near certain
     NO. Just 3 of them (1 in the pilot) resolved early while their market
     was still open, so whether they were kept depended on how they
     resolved.

## Exploration results

297 questions, 232 from the 2026-03-15 set and 65 from the 2026-10-11 set (see
[the exploration README](data/exploration/README.md)), forecast by Haiku 4.5
(`data/results/run_20261120T025349Z.csv`) and Opus 4.5
(`data/results/run_20261120T030940Z.csv`) from the same evidence. Each has its
two summary files (`_summary.json` and `_drop_maybe_settled_summary.json`), and
H's check of both models together has two more, named after Haiku's run
(`_both_models_summary.json` and
`_both_models_drop_maybe_settled_summary.json`). Haiku moved 243 forecasts and
Opus 224. The README gives the baseline and H on all questions. Cells are
estimate [95% CI], except that H's intervals are 98%.

### H without the questions that may have been settled

The second value of H leaves out 74 questions: every ACLED question, and
every market priced 0.05 or less or 0.95 or more at the freeze (see
[Answers already public at the freeze](data/exploration/README.md#answers-already-public-at-the-freeze)).
That leaves 223 questions, of which Haiku moved 193 and Opus 165. Cells give
the large side's share vs the small side's in %, then the gap in points
[98% CI], rounded after subtracting, for both models' moves together.

| measure | top quarter, Brier | top quarter, log loss | top half, Brier | top half, log loss |
| --- | --- | --- | --- | --- |
| Δ² | 0 vs 99, −99 [−100, +28] | 18 vs 100, −82 [−100, +93] | 35 vs 100, −65 [−100, +57] | 55 vs 99, −43 [−100, +85] |
| KL | 0 vs 99, −99 [−100, +25] | 0 vs 99, −99 [−100, +87] | 19 vs 94, −75 [−100, +39] | 46 vs 97, −50 [−100, +73] |
| UR_B | 23 vs 57, −34 [−100, +98] | 0 vs 88, −88 [−100, +61] | 38 vs 58, −20 [−100, +100] | 0 vs 93, −93 [−100, +90] |
| UR_L | 15 vs 59, −44 [−100, +95] | 0 vs 88, −88 [−100, +44] | 49 vs 50, −1 [−100, +100] | 0 vs 91, −91 [−100, +91] |
| \|Z\| | 11 vs 85, −75 [−100, +92] | 50 vs 82, −33 [−100, +97] | 28 vs 100, −72 [−100, +93] | 53 vs 95, −41 [−100, +98] |
| \|KO\| | 0 vs 99, −99 [−100, +75] | 32 vs 98, −66 [−100, +91] | 32 vs 99, −67 [−100, +83] | 52 vs 100, −48 [−100, +94] |

H does not hold here either. The small side leads in all 24 gaps, but every
interval includes 0.

### H for each model alone

The same comparisons on all 297 questions, within each model's own moves. H
does not ask for these intervals, only for the direction of each gap. Cells are
as in the table above.

**Haiku 4.5**

| measure | top quarter, Brier | top quarter, log loss | top half, Brier | top half, log loss |
| --- | --- | --- | --- | --- |
| Δ² | 0 vs 99, −99 [−100, +29] | 28 vs 99, −72 [−100, +97] | 48 vs 86, −39 [−100, +92] | 68 vs 76, −8 [−100, +97] |
| KL | 0 vs 98, −98 [−100, +4] | 0 vs 99, −99 [−100, +68] | 32 vs 98, −66 [−100, +78] | 59 vs 99, −40 [−100, +88] |
| UR_B | 94 vs 17, +76 [−98, +100] | 0 vs 83, −83 [−100, +99] | 79 vs 1, +77 [−93, +100] | 0 vs 90, −90 [−100, +99] |
| UR_L | 60 vs 47, +12 [−99, +100] | 0 vs 90, −90 [−100, +99] | 86 vs 0, +86 [−90, +100] | 0 vs 87, −87 [−100, +99] |
| \|Z\| | 20 vs 75, −55 [−100, +94] | 71 vs 65, +6 [−100, +99] | 52 vs 48, +4 [−100, +97] | 74 vs 0, +74 [−100, +100] |
| \|KO\| | 0 vs 100, −100 [−100, +53] | 12 vs 100, −88 [−100, +79] | 40 vs 96, −56 [−100, +95] | 63 vs 98, −35 [−100, +99] |

**Opus 4.5**

| measure | top quarter, Brier | top quarter, log loss | top half, Brier | top half, log loss |
| --- | --- | --- | --- | --- |
| Δ² | 2 vs 89, −86 [−100, +47] | 0 vs 94, −94 [−100, +52] | 66 vs 73, −7 [−98, +49] | 55 vs 88, −33 [−100, +65] |
| KL | 37 vs 96, −59 [−100, +66] | 23 vs 97, −74 [−100, +68] | 66 vs 76, −10 [−99, +57] | 56 vs 85, −29 [−100, +79] |
| UR_B | 84 vs 84, +1 [−100, +100] | 63 vs 81, −17 [−100, +100] | 81 vs 86, −5 [−100, +100] | 56 vs 87, −31 [−100, +100] |
| UR_L | 71 vs 88, −17 [−100, +100] | 46 vs 84, −38 [−100, +99] | 74 vs 90, −16 [−100, +100] | 45 vs 90, −45 [−100, +99] |
| \|Z\| | 72 vs 95, −23 [−100, +99] | 55 vs 93, −38 [−100, +97] | 63 vs 96, −33 [−100, +99] | 56 vs 100, −44 [−100, +98] |
| \|KO\| | 44 vs 100, −56 [−100, +92] | 39 vs 100, −61 [−100, +95] | 49 vs 85, −35 [−100, +41] | 40 vs 84, −44 [−100, +60] |

Every interval includes 0, so no side is clearly ahead for either model alone.
The small side leads in 20 of the 24 top quarter gaps and in 20 of the 24 top
half gaps. For Δ², KL and |KO|, both models point to the small side in every
gap.

### All moves pooled, and the top halves

λ̂ and c\* over every moved forecast (`all_moved` in the summary JSON), and
over each measure's top half (`brier` and `log_loss` under `hypothesis`). The
pilot row comes from the pilot run. Cells are estimate [95% CI].

| run | moved | λ̂ | c\* |
| --- | --- | --- | --- |
| Pilot (Haiku 4.5) | 81 | 0.80 [0.41, 1.09] | 0.72 [0.43, 1.17] |
| Haiku 4.5 | 243 | 0.59 [0.33, 0.86] | 0.67 [0.24, 0.95] |
| Opus 4.5 | 224 | 0.71 [0.39, 1.06] | 0.67 [0.36, 1.03] |

Top halves (point estimates, since the JSON gives intervals only for the gaps):

| measure | Haiku λ̂ | Haiku c\* | Opus λ̂ | Opus c\* |
| --- | --- | --- | --- | --- |
| Δ² | 0.58 | 0.67 | 0.63 | 0.59 |
| KL | 0.55 | 0.63 | 0.63 | 0.59 |
| UR_B | 0.68 | 0.43 | 0.70 | 0.56 |
| UR_L | 0.72 | 0.46 | 0.66 | 0.53 |
| \|Z\| | 0.59 | 0.69 | 0.62 | 0.58 |
| \|KO\| | 0.56 | 0.65 | 0.58 | 0.56 |

- **All moves.** Every estimate is below 1, and every interval lies above 0:
  on average the moves went the right way but too far. Only Haiku's
  intervals lie below 1. The pilot's and Opus's include 1.
- **Weights.** λ̂ weights each move by its squared size (Δ²), so the pooled
  value mostly reflects the largest moves.
- **Top halves.** Every top half was below 1 too (λ̂ 0.55 to 0.72, c\* 0.43
  to 0.69). The moves were too large overall, so a top half below 1 does not
  by itself show that a measure picked out worse moves. That is why H compares
  two sides.

### SQ1 on the exploration

**Haiku 4.5**

| measure | Brier: Pearson | Brier: Spearman | log loss: Pearson | log loss: Spearman |
| --- | --- | --- | --- | --- |
| Δ² | +0.04 [−0.31, +0.39] | +0.14 [−0.01, +0.28] | +0.21 [−0.30, +0.50] | +0.14 [−0.01, +0.29] |
| KL | +0.20 [−0.34, +0.45] | +0.11 [−0.03, +0.26] | +0.71 [−0.34, +0.91] | +0.11 [−0.04, +0.26] |
| UR_B | −0.02 [−0.23, +0.21] | +0.35 [+0.20, +0.50] | −0.22 [−0.40, +0.14] | +0.39 [+0.23, +0.53] |
| UR_L | −0.04 [−0.25, +0.20] | +0.35 [+0.21, +0.49] | −0.25 [−0.45, +0.13] | +0.39 [+0.24, +0.53] |
| \|Z\| | +0.03 [−0.16, +0.22] | +0.21 [+0.09, +0.34] | +0.03 [−0.25, +0.19] | +0.23 [+0.10, +0.36] |
| \|KO\| | +0.01 [−0.19, +0.22] | +0.10 [−0.04, +0.24] | +0.05 [−0.25, +0.23] | +0.10 [−0.05, +0.25] |

**Opus 4.5**

| measure | Brier: Pearson | Brier: Spearman | log loss: Pearson | log loss: Spearman |
| --- | --- | --- | --- | --- |
| Δ² | −0.05 [−0.46, +0.45] | +0.16 [+0.02, +0.30] | −0.12 [−0.53, +0.45] | +0.17 [+0.03, +0.31] |
| KL | −0.06 [−0.46, +0.42] | +0.14 [−0.00, +0.28] | −0.10 [−0.52, +0.44] | +0.15 [+0.01, +0.29] |
| UR_B | +0.01 [−0.20, +0.24] | +0.32 [+0.17, +0.46] | −0.04 [−0.26, +0.26] | +0.35 [+0.20, +0.49] |
| UR_L | +0.00 [−0.21, +0.23] | +0.32 [+0.17, +0.46] | −0.04 [−0.28, +0.25] | +0.35 [+0.20, +0.49] |
| \|Z\| | +0.05 [−0.17, +0.27] | +0.24 [+0.12, +0.36] | +0.02 [−0.21, +0.28] | +0.27 [+0.14, +0.38] |
| \|KO\| | +0.04 [−0.18, +0.28] | +0.12 [−0.01, +0.26] | +0.02 [−0.21, +0.29] | +0.14 [−0.00, +0.28] |

- **Size measures.** Their Pearson is near 0, because the largest moves
  pointed away from the outcome about as often as toward it (10 of Haiku's
  and 9 of Opus's 20 largest moves by Δ² pointed away). Haiku's KL under log
  loss (+0.71) is the exception, and one question carries it (see the
  [notes](#notes-on-the-exploration)). Their Spearman is small and positive
  (+0.10 to +0.27), and the intervals of |Z| lie above 0 in both models.
- **Uncertainty reductions.** UR_B and UR_L keep the pilot's positive
  Spearman (+0.32 to +0.39, every interval above 0), but their Pearson is
  −0.25 to +0.01.

### SQ2 on the exploration

Each measure's 4 within source groups (1 = lowest, 4 = top), as in the
[pilot table](#sq2-justification-by-group).

**Haiku 4.5**

| measure | group | n | Brier achieved | λ̂ | log-loss achieved | c\* | share (Brier / log) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Δ² | 1 | 60 | +0.002 [−0.006, +0.010] | +1.09 [−1.32, +2.94] | +0.003 [−0.017, +0.036] | +0.68 [−0.36, +1.68] | 99% / 77% |
| Δ² | 2 | 61 | +0.004 [−0.007, +0.036] | +0.68 [+0.16, +1.88] | +0.013 [−0.021, +0.098] | +0.69 [+0.24, +1.63] | 78% / 76% |
| Δ² | 3 | 60 | +0.061 [−0.008, +0.100] | +1.19 [+0.40, +1.59] | +0.120 [−0.116, +0.220] | +1.06 [+0.06, +1.81] | 97% / 100% |
| Δ² | 4 | 62 | −0.029 [−0.114, +0.076] | +0.40 [+0.10, +0.77] | +0.033 [−0.355, +0.641] | +0.57 [+0.03, +0.95] | 0% / 28% |
| KL | 1 | 56 | −0.002 [−0.010, +0.015] | +0.13 [−1.69, +2.88] | −0.003 [−0.022, +0.045] | +0.27 [−0.87, +2.51] | 0% / 0% |
| KL | 2 | 62 | +0.018 [−0.004, +0.047] | +1.34 [+0.35, +2.22] | +0.052 [−0.005, +0.121] | +1.31 [+0.42, +2.26] | 94% / 95% |
| KL | 3 | 59 | +0.056 [−0.005, +0.097] | +1.18 [+0.44, +1.56] | +0.129 [−0.047, +0.218] | +1.16 [+0.28, +1.62] | 98% / 98% |
| KL | 4 | 66 | −0.033 [−0.122, +0.067] | +0.38 [+0.07, +0.73] | −0.006 [−0.411, +0.601] | +0.52 [−0.05, +0.94] | 0% / 0% |
| UR_B | 1 | 56 | −0.020 [−0.086, +0.061] | +0.37 [−0.08, +0.85] | +0.159 [−0.189, +0.801] | +0.82 [−0.14, +1.02] | 0% / 89% |
| UR_B | 2 | 62 | +0.019 [−0.034, +0.066] | +0.81 [−0.07, +1.38] | +0.041 [−0.080, +0.143] | +0.78 [−0.11, +1.36] | 95% / 92% |
| UR_B | 3 | 62 | +0.007 [−0.041, +0.074] | +0.57 [+0.05, +1.47] | +0.004 [−0.108, +0.163] | +0.51 [+0.07, +1.84] | 44% / 14% |
| UR_B | 4 | 63 | +0.027 [−0.038, +0.070] | +0.80 [+0.16, +1.24] | −0.023 [−0.295, +0.148] | +0.38 [−0.09, +1.25] | 94% / 0% |
| UR_L | 1 | 56 | −0.018 [−0.086, +0.059] | +0.39 [−0.09, +0.85] | +0.165 [−0.191, +0.792] | +0.83 [−0.17, +1.02] | 0% / 90% |
| UR_L | 2 | 62 | +0.010 [−0.041, +0.067] | +0.65 [−0.10, +1.31] | +0.016 [−0.095, +0.148] | +0.60 [−0.15, +1.32] | 70% / 57% |
| UR_L | 3 | 60 | +0.030 [−0.029, +0.078] | +0.90 [+0.15, +1.57] | +0.068 [−0.076, +0.174] | +0.92 [+0.16, +2.04] | 99% / 99% |
| UR_L | 4 | 65 | +0.012 [−0.043, +0.065] | +0.61 [+0.14, +1.21] | −0.063 [−0.305, +0.138] | +0.30 [−0.09, +1.18] | 60% / 0% |
| \|Z\| | 1 | 56 | −0.004 [−0.018, +0.009] | −0.09 [−1.90, +1.65] | −0.017 [−0.058, +0.024] | −0.18 [−4.92, +1.07] | 0% / 0% |
| \|Z\| | 2 | 63 | +0.007 [−0.024, +0.058] | +0.69 [−0.07, +1.85] | +0.014 [−0.060, +0.131] | +0.65 [−0.06, +1.62] | 79% / 69% |
| \|Z\| | 3 | 58 | +0.027 [−0.036, +0.104] | +0.69 [+0.24, +1.26] | +0.061 [−0.072, +0.686] | +0.68 [+0.27, +1.34] | 80% / 79% |
| \|Z\| | 4 | 66 | +0.006 [−0.092, +0.080] | +0.53 [+0.08, +0.87] | +0.102 [−0.372, +0.596] | +0.69 [−0.03, +0.98] | 20% / 71% |
| \|KO\| | 1 | 55 | +0.006 [−0.012, +0.022] | +1.26 [−0.84, +2.74] | +0.021 [−0.027, +0.062] | +1.49 [−0.75, +2.92] | 96% / 89% |
| \|KO\| | 2 | 66 | +0.006 [−0.027, +0.049] | +0.72 [−0.18, +1.74] | +0.017 [−0.060, +0.115] | +0.72 [−0.10, +1.79] | 85% / 85% |
| \|KO\| | 3 | 57 | +0.056 [−0.013, +0.100] | +1.12 [+0.36, +1.54] | +0.125 [−0.026, +0.223] | +1.11 [+0.38, +1.66] | 99% / 99% |
| \|KO\| | 4 | 65 | −0.027 [−0.111, +0.071] | +0.39 [+0.08, +0.77] | +0.013 [−0.386, +0.605] | +0.54 [−0.01, +0.95] | 0% / 12% |

**Opus 4.5**

| measure | group | n | Brier achieved | λ̂ | log-loss achieved | c\* | share (Brier / log) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Δ² | 1 | 53 | +0.001 [−0.005, +0.020] | +0.95 [−1.23, +5.34] | −0.004 [−0.040, +0.060] | +0.25 [−1.66, +2.84] | 100% / 0% |
| Δ² | 2 | 59 | +0.024 [+0.001, +0.045] | +2.27 [+0.59, +3.73] | +0.067 [+0.005, +0.122] | +2.06 [+0.60, +3.81] | 69% / 74% |
| Δ² | 3 | 54 | +0.036 [−0.019, +0.065] | +1.28 [+0.08, +1.82] | +0.089 [−0.044, +0.160] | +1.24 [+0.15, +1.96] | 95% / 96% |
| Δ² | 4 | 58 | +0.001 [−0.071, +0.093] | +0.50 [+0.19, +0.95] | −0.013 [−0.214, +0.236] | +0.48 [+0.18, +0.93] | 2% / 0% |
| KL | 1 | 58 | +0.011 [−0.003, +0.027] | +3.54 [−0.30, +6.22] | +0.022 [−0.030, +0.066] | +2.35 [−1.65, +4.60] | 48% / 66% |
| KL | 2 | 51 | +0.016 [−0.006, +0.043] | +1.53 [+0.08, +3.24] | +0.045 [−0.010, +0.117] | +1.44 [+0.26, +3.17] | 88% / 91% |
| KL | 3 | 57 | +0.022 [−0.021, +0.061] | +0.99 [+0.02, +1.70] | +0.054 [−0.048, +0.147] | +0.96 [+0.12, +1.83] | 100% / 100% |
| KL | 4 | 58 | +0.012 [−0.069, +0.094] | +0.56 [+0.20, +0.96] | +0.020 [−0.206, +0.245] | +0.53 [+0.20, +0.94] | 37% / 23% |
| UR_B | 1 | 55 | +0.015 [−0.053, +0.069] | +0.64 [−0.03, +1.14] | +0.058 [−0.120, +0.218] | +0.70 [+0.02, +1.09] | 68% / 76% |
| UR_B | 2 | 55 | +0.018 [−0.020, +0.085] | +1.01 [+0.05, +2.22] | +0.042 [−0.048, +0.192] | +1.00 [+0.02, +2.82] | 100% / 100% |
| UR_B | 3 | 56 | +0.009 [−0.035, +0.056] | +0.67 [−0.04, +1.98] | +0.008 [−0.101, +0.120] | +0.54 [−0.11, +2.60] | 75% / 39% |
| UR_B | 4 | 58 | +0.019 [−0.038, +0.061] | +0.72 [+0.16, +1.31] | +0.032 [−0.151, +0.158] | +0.57 [+0.15, +1.74] | 84% / 63% |
| UR_L | 1 | 55 | +0.012 [−0.051, +0.069] | +0.61 [−0.03, +1.15] | +0.047 [−0.118, +0.215] | +0.67 [+0.01, +1.10] | 58% / 68% |
| UR_L | 2 | 55 | +0.028 [−0.020, +0.091] | +1.18 [+0.09, +2.07] | +0.065 [−0.045, +0.209] | +1.22 [+0.12, +2.98] | 98% / 97% |
| UR_L | 3 | 56 | +0.010 [−0.035, +0.058] | +0.69 [−0.04, +2.07] | +0.009 [−0.103, +0.122] | +0.55 [−0.18, +2.74] | 79% / 43% |
| UR_L | 4 | 58 | +0.013 [−0.041, +0.057] | +0.65 [+0.11, +1.26] | +0.020 [−0.160, +0.149] | +0.52 [+0.13, +1.63] | 71% / 46% |
| \|Z\| | 1 | 56 | +0.014 [−0.006, +0.033] | +2.55 [−0.14, +5.05] | +0.035 [−0.019, +0.095] | +1.45 [−0.13, +2.60] | 63% / 88% |
| \|Z\| | 2 | 54 | +0.018 [−0.021, +0.049] | +0.98 [−0.24, +1.85] | +0.038 [−0.056, +0.118] | +0.84 [−0.36, +1.62] | 100% / 95% |
| \|Z\| | 3 | 56 | +0.002 [−0.028, +0.066] | +0.53 [+0.05, +1.43] | +0.017 [−0.061, +0.179] | +0.61 [+0.10, +1.54] | 20% / 57% |
| \|Z\| | 4 | 58 | +0.027 [−0.058, +0.096] | +0.65 [+0.20, +1.10] | +0.050 [−0.188, +0.242] | +0.58 [+0.19, +1.11] | 72% / 55% |
| \|KO\| | 1 | 49 | +0.016 [−0.002, +0.038] | +2.45 [+0.25, +5.03] | +0.035 [−0.003, +0.090] | +2.36 [+0.33, +5.68] | 65% / 67% |
| \|KO\| | 2 | 60 | +0.025 [−0.007, +0.052] | +1.44 [+0.15, +2.27] | +0.059 [−0.021, +0.131] | +1.52 [+0.07, +2.95] | 91% / 90% |
| \|KO\| | 3 | 57 | +0.006 [−0.036, +0.051] | +0.64 [−0.24, +1.44] | +0.009 [−0.096, +0.118] | +0.56 [−0.25, +1.42] | 69% / 43% |
| \|KO\| | 4 | 58 | +0.014 [−0.064, +0.096] | +0.57 [+0.20, +1.02] | +0.036 [−0.196, +0.261] | +0.56 [+0.21, +1.00] | 44% / 39% |

- **Top groups (4).** Every top group's moves were too large (λ̂ 0.38 to
  0.80, c\* 0.30 to 0.69). For Δ² and KL, the top group's λ̂ interval lies
  below 1 in both models. For Haiku, the top groups of Δ², KL and |KO|
  made the Brier score slightly worse (achieved −0.027 to −0.033, each
  interval including 0).
- **Groups 1 and 2.** Their λ̂ is positive in 23 of the 24 cells, and for
  Opus often above 1 (moves too small), where the pilot's was negative in
  11 of 12. Pooled, the small side was usually closer to the right size than
  the large side ([H for each model alone](#h-for-each-model-alone)).
- **Movement.** The low half holds 6 to 15% of the movement (ΣΔ²) for the
  size measures (pilot 2 to 7%) and about half for UR_B and UR_L (pilot
  13%). No c\* interval in these tables reaches the ±50 cap.
- **By source.** λ̂ ranges from −0.62 (yfinance) to +1.51 (fred) for Haiku
  and from −0.51 (infer) to +2.92 (fred) for Opus. All sources, with c\*,
  are in the summary JSON files.

### SQ3 on the exploration

One source held out at a time (D > 0 = rule wins).

**Haiku 4.5**

| measure | Brier: D | log loss: D | keep p in groups (chosen from all data, Brier / log) |
| --- | --- | --- | --- |
| Δ² | +0.004 [−0.033, +0.028] | −0.065 [−0.221, +0.086] | 4 / none |
| KL | +0.009 [−0.031, +0.030] | −0.056 [−0.212, +0.103] | 1, 4 / 1, 4 |
| UR_B | −0.008 [−0.036, +0.019] | −0.104 [−0.217, +0.065] | 1 / 4 |
| UR_L | −0.004 [−0.036, +0.019] | −0.075 [−0.217, +0.070] | 1 / 4 |
| \|Z\| | −0.021 [−0.037, +0.021] | −0.080 [−0.213, +0.086] | 1 / 1 |
| \|KO\| | +0.005 [−0.035, +0.025] | −0.061 [−0.217, +0.089] | 4 / none |

**Opus 4.5**

| measure | Brier: D | log loss: D | keep p in groups (chosen from all data, Brier / log) |
| --- | --- | --- | --- |
| Δ² | −0.009 [−0.023, +0.015] | −0.022 [−0.060, +0.048] | none / 1, 4 |
| KL | −0.007 [−0.024, +0.014] | −0.019 [−0.064, +0.041] | none / none |
| UR_B | −0.010 [−0.028, +0.010] | −0.019 [−0.072, +0.021] | none / none |
| UR_L | −0.010 [−0.028, +0.009] | −0.018 [−0.072, +0.021] | none / none |
| \|Z\| | −0.008 [−0.025, +0.011] | −0.014 [−0.066, +0.036] | none / none |
| \|KO\| | −0.003 [−0.026, +0.012] | −0.033 [−0.067, +0.037] | none / none |

Every D interval includes 0, as in the pilot.

### Notes on the exploration

- **A prior of exactly 0.** Haiku's prior for "Will Cooper Flagg win the
  2025–26 NBA Rookie of the Year award?" was exactly 0. Its reasoning put
  him in the 2024 draft, so it judged him a second year player who could
  not win (he was the first pick of the 2025 draft). With the evidence it
  moved to 0.72, and he won. Log loss clips r to [1e-6, 1 − 1e-6], so this
  prior scores −log(1e-6) ≈ 13.8, and the question's improvement of 13.5
  adds 13.5 / 297 ≈ +0.045 to Haiku's mean log loss improvement of +0.035.
  Without it, that mean is −0.011, and Haiku's SQ1 Pearson for KL under log
  loss is −0.14 instead of +0.71. With a clip of 0.01, the mean is +0.004.
  The clip also enters c\* and the measures KL, UR_L and |KO|. Opus has
  one forecast of exactly 0 too (next note), but it was right, so its
  results barely depend on the clip.
- **An AskNews text with last year's results.** Opus moved its forecast
  that Arizona wins the 2026 NCAA men's tournament from 0.07 to exactly 0.
  Its reasoning cites a snippet saying Arizona lost to Duke in the Sweet 16.
  That snippet is the AskNews text of an NCAA.com bracket page dated
  2026-01-28, which describes the 2025 tournament's results with 2026
  dates. The page is dated before the freeze (2026-03-06), so the leakage
  audit passes it (see [Step 3](#step-3-evidence)). Arizona did not win, so
  the move counts as right. It is small (Δ² ≈ 0.005), so it barely changes
  any result. Haiku, reading the same text, moved from 0.04 to 0.01.

## Earlier forms of H

**First form, until 2026-12-28.** H compared λ̂ and c\* themselves, for each
measure and each model alone. A measure passed when its top half's λ̂ and c\*
were both higher than its low half's, each gap with a 95% interval above 0.

- **Why it changed.** A higher λ̂ means better justified moves only up to 1
  (see [Why H has this form](#why-h-has-this-form)). Above 1, the first form
  rated moves that stopped short of the right size above moves of the right
  size.
- **What that changes.** For Opus, the λ̂ gap's interval lies entirely below 0
  for Δ² and KL, so its small moves seemed better justified than its large
  ones. But the small moves were too small (the low half's λ̂ is 2.08 for Δ²
  and 1.96 for KL) and the large ones too large (0.63 for both). So the two
  halves' shares are close, and the intervals of the share gaps include 0.

**Second form, 2026-12-28 to 2026-12-29.** H compared the halves' shares, but
otherwise kept the first form: it checked each measure and each model alone,
and it passed only if the top half was ahead.

- **What it found.** On the exploration run, all 24 of its gaps (six measures,
  two scores, two models) had 95% intervals that include 0, with or without the
  questions that may have been settled.
- **Why it changed.** It counted a clear lead of the low half as a failure,
  although that would answer the main question too. It could easily miss a
  pattern that sits only in the top quarter, and each check used only one
  model's moves (see [Why H has this form](#why-h-has-this-form)).

**Why only the test run can test H.** These reasons lie in what a share means
and in what H should answer. But the exploration's outcomes had been seen by
then, so neither the pilot nor the exploration run can test the current form.
Only the test run can, after the preregistration has fixed H. On the pilot and
the exploration run, H holds in none of its forms: the first two passed for no
measure, and in the current one no side is clearly ahead.

**Tables of the first form.** Each gap is the top half minus the low half
[95% CI]. The second form's gaps are now the top half columns of
[H for each model alone](#h-for-each-model-alone) and of the README's
[pilot table](README.md#pilot-results-exploratory), there with 98% intervals.

**Pilot**

| measure | λ̂ gap (Brier) | c\* gap (log loss) | H passes |
| --- | --- | --- | --- |
| Δ² | +1.83 [−1.11, +4.63] | +0.96 [−0.31, +5.19] | no |
| KL | +2.43 [−0.32, +4.75] | +1.12 [+0.08, +6.34] | no |
| UR_B | +1.39 [−0.31, +2.23] | +1.63 [−0.14, +4.62] | no |
| UR_L | +1.45 [−0.31, +2.22] | +1.80 [−0.11, +6.05] | no |
| \|Z\| | +1.21 [−1.36, +4.01] | +1.43 [−0.53, > +50] | no |
| \|KO\| | +1.29 [−0.74, +3.96] | +1.12 [−0.66, +6.48] | no |

An interval end shown as > +50 reaches the cap of the c\* search. For |Z|, the
low half's c\* sits at the −50 cap in about 3% of resamples. In those resamples
the gap is the top half's c\* plus 50, the largest gaps of all. They make up
more than the top 2.5%, so the interval's top end (+50.67) is one of them.

**Exploration**

| measure | Haiku λ̂ gap | Haiku c\* gap | Opus λ̂ gap | Opus c\* gap |
| --- | --- | --- | --- | --- |
| Δ² | −0.15 [−1.24, +0.40] | −0.02 [−0.92, +0.45] | −1.45 [−2.86, −0.18] | −0.93 [−1.96, +0.14] |
| KL | −0.60 [−1.48, +0.23] | −0.48 [−1.46, +0.27] | −1.33 [−2.71, −0.01] | −1.05 [−2.29, +0.19] |
| UR_B | +0.18 [−0.34, +0.80] | −0.39 [−0.80, +0.53] | −0.03 [−0.70, +0.72] | −0.19 [−0.73, +0.76] |
| UR_L | +0.25 [−0.31, +0.83] | −0.33 [−0.78, +0.58] | −0.10 [−0.74, +0.68] | −0.24 [−0.76, +0.73] |
| \|Z\| | +0.01 [−1.03, +0.77] | +0.17 [−0.69, +0.91] | −0.61 [−1.39, +0.53] | −0.39 [−1.05, +0.51] |
| \|KO\| | −0.26 [−1.17, +0.62] | −0.22 [−1.20, +0.63] | −1.06 [−1.97, +0.02] | −1.17 [−2.47, +0.07] |

**Exploration without the 74 questions that may have been settled**

| measure | Haiku λ̂ gap | Haiku c\* gap | Opus λ̂ gap | Opus c\* gap |
| --- | --- | --- | --- | --- |
| Δ² | −0.30 [−1.45, +0.64] | −0.12 [−1.33, +0.66] | −0.72 [−2.43, +0.31] | −0.54 [−2.13, +0.47] |
| KL | −0.73 [−1.74, +0.38] | −0.56 [−1.83, +0.45] | −0.95 [−2.36, +0.44] | −0.77 [−2.28, +0.58] |
| UR_B | +0.13 [−0.45, +0.77] | −0.46 [−0.90, +0.52] | −0.31 [−1.05, +0.61] | −0.49 [−1.05, +0.46] |
| UR_L | +0.20 [−0.44, +0.79] | −0.43 [−0.90, +0.54] | −0.31 [−1.05, +0.60] | −0.49 [−1.05, +0.46] |
| \|Z\| | −0.36 [−1.30, +0.85] | −0.07 [−0.97, +1.00] | −0.45 [−1.69, +0.55] | −0.39 [−1.36, +0.43] |
| \|KO\| | +0.12 [−1.27, +0.90] | +0.25 [−1.31, +0.98] | −1.18 [−2.21, +0.07] | −1.41 [−2.78, +0.20] |
