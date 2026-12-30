"""How often H holds in simulated tests, built from the p and q of two models' results CSVs.

A simulated test copies the runs' questions, each copy with its own events, and draws new outcomes in which
the large and the small values of one measure have different true λ. H is then checked as in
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
# True λ of each model, the same for all its moves, so that H can hold only by luck.
NO_DIFFERENCE = ((1, 1), (0.8, 0.8), (0.7, 0.7), (0.6, 0.6), (0.5, 0.9))
FAMILY_CORR = 0.3  # assumed correlation between the outcomes of one dataset family
TESTS, RESAMPLES = 1000, 1000  # simulated tests per case, bootstrap resamples per test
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

    It stays as close as possible to the models' average of p + λ(q - p) while every part has exactly its λ,
    that is, the sum of d * (chance - p) over the part is λ times its sum of d ** 2.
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
    args = parser.parse_args()
    df = pd.concat([pd.read_csv(f).assign(model=f.stem) for f in args.csv], ignore_index=True)
    df = df.assign(family=ar.families(df), question=df.groupby(["source", "freeze_datetime", "id"]).ngroup())
    df = df.loc[df.index.repeat(np.where(df["source"].isin(ar.DATASET_SOURCES), args.copies[1], args.copies[0]))]
    df = df.assign(copy=df.groupby(level=0).cumcount())
    mv = df[df["p_he"] != df["p_h"]]
    p, q, model = (mv[c].to_numpy() for c in ("p_h", "p_he", "model"))
    d, src, question = q - p, (mv["model"] + "|" + mv["source"]).to_numpy(), pd.factorize(mv["question"])[0]
    family, event = (mv.groupby([c, "copy"]).ngroup().to_numpy() for c in ("family", "question"))
    rows = [model == f.stem for f in args.csv]  # each model's moves
    measures = shift_measures(p, q, ar.LOG_LOSS_EPS)
    groups = {m: within_source_groups(x, src, ar.GROUPS) for m, x in measures.items()}

    cases = []  # label, and the chance that y = 1 for each move
    for name, hi, lo in PATTERNS:
        for m, g in groups.items():
            large = g > ar.H_COMPARISONS[name]
            parts = [side & r for side in (large, ~large) for r in rows]
            lam = np.where(large, np.where(rows[0], *hi), np.where(rows[0], *lo))
            cases.append((f"{name} {hi} vs {lo}, {m}", true_chances(lam, parts, question, p, d)))
    for lams in NO_DIFFERENCE:
        parts = [part & r for g in groups.values() for part in (g <= 2, g == 3, g == 4) for r in rows]
        lam = np.where(rows[0], *lams)
        cases.append((f"no difference, λ {lams[0]} and {lams[1]}", true_chances(lam, parts, question, p, d)))

    rng = np.random.default_rng(ar.CI_SEED)
    shared, own = (rng.standard_normal((i.max() + 1, TESTS))[i] for i in (family, event))
    luck = stats.norm.cdf(np.sqrt(FAMILY_CORR) * shared + np.sqrt(1 - FAMILY_CORR) * own)
    pools = [np.flatnonzero(family == f) for f in range(family.max() + 1)]
    draws = [np.arange(len(p))]  # the simulated test itself, then its resamples
    draws += [np.concatenate([pools[j] for j in rng.integers(len(pools), size=len(pools))]) for _ in range(RESAMPLES)]
    tail = 50 * (1 - ar.H_CONFIDENCE)
    ahead = np.zeros((len(cases), len(measures), TESTS), dtype=bool)  # is a side clearly ahead for this measure?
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
                low, high = np.percentile(gaps[:, :, 1:].mean(axis=0), [tail, 100 - tail], axis=1)
                for sign, end in ((1, low), (-1, high)):
                    ahead[c, j] |= (sign * end > 0).all(axis=0) & (sign * gaps[:, :, 0] > 0).all(axis=(0, 1))

    print(f"{len(df) // 2} questions: percent of {TESTS} simulated tests in which H holds,")
    print("and in which a side is clearly ahead for each measure")
    print(f"{'true λ of the large vs the small side':<48}{'H':>7} |" + "".join(f"{m:>9}" for m in measures))
    for (label, _), hits in zip(cases, ahead):
        print(f"{label:<48}{100 * hits.any(axis=0).mean():7.1f} |" + "".join(f"{100 * h.mean():9.1f}" for h in hits))


if __name__ == "__main__":
    main()
