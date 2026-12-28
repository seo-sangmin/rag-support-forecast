"""How often H passes in simulated tests, built from the p and q of one results CSV.

A simulated test copies the run's questions, each copy with its own events, and draws new outcomes in
which a measure's top half has one true λ and its low half another. H is then checked as in
analyze_results.py: families are resampled, groups rebuilt, and both share gaps must be above 0.
DETAILS.md ("Power and test size") explains the cases.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import special, stats

import analyze_results as ar  # also puts src/ on sys.path
from rag_forecast.metrics import shift_measures, within_source_groups  # noqa: E402

COPIES = (3, 6, 10)  # test sizes, in copies of the run
CASES = ((1, 0), (0.8, 0), (0.6, 0), (1, 0.5), (1, 1), (0.8, 0.8), (0.6, 0.6))  # true λ of the top and the low half
FAMILY_CORR = 0.3  # assumed correlation between the outcomes of one dataset family
TESTS, RESAMPLES = 2000, 400  # simulated tests per case, bootstrap resamples per test
# Scales tried for c*. Moves that help have c* above 0, and moves that do not help have share 0 anyway.
SCALES = np.r_[np.arange(60) / 20, np.geomspace(3, ar.C_STAR_CAP, 30)]


def top_half(measure, source):
    return within_source_groups(measure, source, ar.GROUPS) > ar.GROUPS // 2


def shares(counts, p, q, y):
    """One half's Brier and log loss shares (axis 0) in each resample (axis 1) of each simulated test (axis 2).

    counts: how often each resample (row) draws each question (column) into this half.
    y: the outcome of each question (row) in each simulated test (column).
    """
    d, (lp, lq) = q - p, special.logit(np.clip([p, q], ar.LOG_LOSS_EPS, 1 - ar.LOG_LOSS_EPS))
    lam = np.maximum(counts @ (d[:, None] * (y - p[:, None])) / (counts @ d**2)[:, None], 0.5)  # 0.5 gives share 0
    # The half's log loss gain at scale c is fixed(c) + c * slope, and only slope depends on the outcomes.
    fixed = counts @ (np.logaddexp(0, lp)[:, None] - np.logaddexp(0, lp[:, None] + SCALES * (lq - lp)[:, None]))
    slope = counts @ ((lq - lp)[:, None] * y)
    best = np.stack([(fixed + SCALES * s[:, None]).max(axis=1) for s in slope.T], axis=1)
    gain = np.maximum(fixed[:, SCALES == 1] + slope, 0)
    return np.stack([(2 * lam - 1) / lam**2, gain / np.maximum(best, 1e-12)])


def main() -> None:
    parser = argparse.ArgumentParser(description="How often H passes in simulated tests, from a per-question results CSV.")
    parser.add_argument("csv", type=Path, help="Path to per-question results CSV.")
    df = pd.read_csv(parser.parse_args().csv)
    family = np.where(
        df["source"].isin(ar.DATASET_SOURCES),
        df["source"] + "|" + df["resolution_date"].astype(str),
        df["source"] + "|" + df["id"].astype(str),
    )
    moved = (df["p_he"] != df["p_h"]).to_numpy()
    p1, q1, src1 = (df.loc[moved, c].to_numpy() for c in ("p_h", "p_he", "source"))
    fam1 = pd.factorize(family[moved])[0]
    print(f"Percent of {TESTS} simulated tests in which H passes (any = for at least one of the six measures)")
    print(f"{'questions':>9}{'λ top':>7}{'λ low':>7} |" + "".join(f"{m:>9}" for m in [*shift_measures(p1, q1), "any"]))
    for k in COPIES:
        rng = np.random.default_rng(ar.CI_SEED)
        p, q, src = np.tile(p1, k), np.tile(q1, k), np.tile(src1, k)
        fam = np.concatenate([fam1 + i * (fam1.max() + 1) for i in range(k)])
        pools = [np.flatnonzero(fam == f) for f in range(fam.max() + 1)]
        draws = [np.concatenate([pools[j] for j in rng.integers(0, len(pools), size=len(pools))]) for _ in range(RESAMPLES)]
        halves = []  # per measure: which questions are in its top half, and the counts of its low and its top half
        for m in shift_measures(p, q, ar.LOG_LOSS_EPS).values():
            counts = np.zeros((2, RESAMPLES, len(p)))
            for b, i in enumerate(draws):
                np.add.at(counts[:, b], (top_half(m[i], src[i]).astype(int), i), 1)
            halves.append((top_half(m, src), counts))
        shared, own = rng.standard_normal((len(pools), TESTS))[fam], rng.standard_normal((len(p), TESTS))
        luck = stats.norm.cdf(np.sqrt(FAMILY_CORR) * shared + np.sqrt(1 - FAMILY_CORR) * own)
        for hi, lo in CASES:
            passes = []
            for top, (low_counts, top_counts) in halves:
                y = (luck < (p + np.where(top, hi, lo) * (q - p))[:, None]).astype(float)  # y = 1 with chance p + λ(q - p)
                gaps = shares(top_counts, p, q, y) - shares(low_counts, p, q, y)
                passes.append((np.percentile(gaps, 100 * ar.H_ALPHA, axis=1) > 0).all(axis=0))
            row = [*passes, np.any(passes, axis=0)] if hi == lo else passes  # any: only with the same outcomes for all six
            print(f"{k * len(df):>9}{hi:>7}{lo:>7} |" + "".join(f"{100 * x.mean():9.1f}" for x in row), flush=True)


if __name__ == "__main__":
    main()
