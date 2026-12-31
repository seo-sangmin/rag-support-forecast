"""How often H holds in simulated tests, built from the p and q of two models' results CSVs.

A simulated test copies the runs' questions, each copy with its own events, and draws new outcomes
with either different or equal target λ on the two sides. H is then checked as in
analyze_results.py: the two models' shares averaged, families resampled and groups rebuilt.
DETAILS.md ("Power and test size") explains the cases.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, special, stats

import analyze_results as ar  # also puts src/ on sys.path
from rag_forecast.metrics import shift_measures, within_source_groups  # noqa: E402

# The comparison that splits one measure's moves, and the two models' true λ on its large and on its small side.
PATTERNS = (
    ("top_half", (1, 1), (0, 0)),
    ("top_half", (1, 1), (0.586, 0.586)),
    ("top_quarter", (0.5, 0.5), (0.85, 0.85)),
    ("top_quarter", (0.6, 0.6), (0.8, 0.8)),
    ("top_half", (1, 1), (0.6, 1.4)),
)
# Constant λ within each model gives equal Brier shares. Log loss shares can still differ.
EQUAL_BRIER = ((1, 1), (0.8, 0.8), (0.7, 0.7), (0.6, 0.6), (0.5, 0.9))
FAMILY_CORR = 0.3  # correlation between the normal draws for different questions in a dataset family
RESAMPLES = 1000  # bootstrap resamples per simulated test
# Scales tried for c*. Moves that help have c* above 0, and moves that do not help have share 0 anyway.
SCALES = np.r_[np.arange(60) / 20, np.geomspace(3, ar.C_STAR_CAP, 30)]


def shares(counts, p, q, y):
    """One side's Brier and log loss shares (axis 0) in each resample (axis 1) of each simulated test (axis 2).

    counts: how often each resample (row) draws each move (column) into this side.
    y: the outcome of each move (row) in each simulated test (column).
    """
    d, (lp, lq) = q - p, special.logit(np.clip([p, q], ar.LOG_LOSS_EPS, 1 - ar.LOG_LOSS_EPS))
    counts, y = counts.astype(np.float32), y.astype(np.float32)
    parts = d[:, None] * (y - p[:, None]), d**2, (lq - lp)[:, None] * y
    num, den, slope = (counts @ v.astype(np.float32) for v in parts)
    lam = np.maximum(num / den[:, None], 0.5)  # 0.5 gives share 0
    # The side's log loss gain at scale c is fixed(c) + c * slope, and only slope depends on the outcomes.
    fixed = np.logaddexp(0, lp)[:, None] - np.logaddexp(0, lp[:, None] + SCALES * (lq - lp)[:, None])
    fixed = counts @ fixed.astype(np.float32)
    best = np.stack([(fixed + SCALES.astype(np.float32) * s[:, None]).max(axis=1) for s in slope.T], axis=1)
    gain = np.maximum(fixed[:, SCALES == 1] + slope, 0)
    return np.stack([(2 * lam - 1) / lam**2, gain / np.maximum(best, 1e-9)])


def true_chances(lam, parts, question, p, d):
    """The chance that y = 1 for each move, the same for both models' moves on a question.

    The fit targets each part's λ while staying close to the models' average of p + λ(q - p).
    The target is sum(d * (chance - p)) = λ * sum(d ** 2) over the part.
    """
    start = np.bincount(question, p + lam * d) / np.bincount(question)
    size = np.array([(d[r] ** 2).sum() for r in parts])
    a = np.stack([np.bincount(question[r], d[r], len(start)) for r in parts]) / size[:, None]
    b = [lam[r][0] for r in parts] + np.array([(d[r] * p[r]).sum() for r in parts]) / size
    fit = optimize.lsq_linear(np.vstack([1000 * a, np.eye(len(start))]), np.r_[1000 * b, start], bounds=(0, 1))
    return fit.x[question]


def main() -> None:
    parser = argparse.ArgumentParser(description="How often H holds in simulated tests, from two models' results CSVs.")
    parser.add_argument("csv", type=Path, nargs=2, help="Each model's per-question results CSV, on the same questions.")
    parser.add_argument(
        "--copies",
        type=int,
        nargs=2,
        default=(8, 12),
        help="Copies of the runs' market questions and of their dataset questions in a simulated test.",
    )
    parser.add_argument(
        "--check-null", action="store_true",
        help="Run 4,000 tests per equal Brier share case, including λ = 0.75, at 95%%, 98%% and H's confidence level.",
    )
    args = parser.parse_args()
    if args.check_null:
        tests, levels = 4000, (0.95, 0.98, ar.H_CONFIDENCE)
        patterns, equal_cases = (), EQUAL_BRIER + ((0.75, 0.75),)
    else:
        tests, levels = 1000, (ar.H_CONFIDENCE,)
        patterns, equal_cases = PATTERNS, EQUAL_BRIER
    df = ar.read_runs(args.csv)
    df = df.assign(family=ar.families(df), question=df.groupby(["source", "freeze_datetime", "id"]).ngroup())
    df = df.loc[df.index.repeat(np.where(df["source"].isin(ar.DATASET_SOURCES), args.copies[1], args.copies[0]))]
    df = df.assign(copy=df.groupby(level=0).cumcount())
    mv = df[ar.moved_mask(df)]
    p, q, model = (mv[c].to_numpy() for c in ("p_h", "p_he", "model"))
    d, src, question = q - p, (mv["model"] + "|" + mv["source"]).to_numpy(), pd.factorize(mv["question"])[0]
    family, event = (mv.groupby([c, "copy"]).ngroup().to_numpy() for c in ("family", "question"))
    rows = [model == f.stem for f in args.csv]  # each model's moves
    measures = shift_measures(p, q, ar.LOG_LOSS_EPS)
    groups = {m: within_source_groups(x, src, ar.GROUPS) for m, x in measures.items()}

    cases = []  # label, and the chance that y = 1 for each move
    for name, hi, lo in patterns:
        for m, g in groups.items():
            large = g > ar.H_COMPARISONS[name]
            parts = [side & r for side in (large, ~large) for r in rows]
            lam = np.where(large, np.where(rows[0], *hi), np.where(rows[0], *lo))
            cases.append((f"{name} {hi} vs {lo}, {m}", true_chances(lam, parts, question, p, d)))
    for lams in equal_cases:
        parts = [part & r for g in groups.values() for part in (g <= 2, g == 3, g == 4) for r in rows]
        lam = np.where(rows[0], *lams)
        cases.append((f"equal Brier shares, λ {lams[0]} and {lams[1]}", true_chances(lam, parts, question, p, d)))

    rng = np.random.default_rng(ar.CI_SEED)
    shared, own = (rng.standard_normal((i.max() + 1, tests))[i] for i in (family, event))
    luck = stats.norm.cdf(np.sqrt(FAMILY_CORR) * shared + np.sqrt(1 - FAMILY_CORR) * own)
    pools = [np.flatnonzero(family == f) for f in range(family.max() + 1)]
    draws = [np.arange(len(p))]  # the simulated test itself, then its resamples
    draws += [np.concatenate([pools[j] for j in rng.integers(len(pools), size=len(pools))]) for _ in range(RESAMPLES)]
    tails = 50 * (1 - np.array(levels))
    ahead = np.zeros((len(levels), len(cases), len(measures), tests), dtype=bool)
    for j, (m, x) in enumerate(measures.items()):
        counts = np.zeros((ar.GROUPS, len(draws), len(p)), dtype=np.float32)
        for b, i in enumerate(draws):
            np.add.at(counts[:, b], (within_source_groups(x[i], src[i], ar.GROUPS) - 1, i), 1)
        for cut in ar.H_COMPARISONS.values():
            sides = [(counts[cut:, :, r].sum(axis=0), counts[:cut, :, r].sum(axis=0)) for r in rows]
            for c, (_, chance) in enumerate(cases):
                y = luck < chance[:, None]
                gaps = np.stack(
                    [
                        shares(large, p[r], q[r], y[r]) - shares(small, p[r], q[r], y[r])
                        for (large, small), r in zip(sides, rows)
                    ]
                )  # model, score, the test itself and its resamples, simulated test
                bounds = np.percentile(gaps[:, :, 1:].mean(axis=0), np.r_[tails, 100 - tails], axis=1)
                low, high = np.split(bounds, 2)
                for sign, end in ((1, low), (-1, high)):
                    ahead[:, c, j] |= (sign * end > 0).all(axis=1) & (sign * gaps[:, :, 0] > 0).all(axis=(0, 1))

    for level, results in zip(levels, ahead):
        print(f"{len(df) // 2} questions, {level * 100:g}% intervals: percent of {tests} simulated tests in which H holds,")
        print("and in which a side is clearly ahead for each measure")
        print(f"{'true λ of the large vs the small side':<48}{'H':>7} |" + "".join(f"{m:>9}" for m in measures))
        for (label, _), hits in zip(cases, results):
            print(f"{label:<48}{100 * hits.any(axis=0).mean():7.1f} |" + "".join(f"{100 * h.mean():9.1f}" for h in hits))


if __name__ == "__main__":
    main()
