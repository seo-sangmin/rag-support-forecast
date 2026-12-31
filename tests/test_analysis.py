import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import analyze_results as ar
import h_power


@pytest.fixture
def runs(tmp_path):
    paths = [tmp_path / "haiku.csv", tmp_path / "opus.csv"]
    rows = pd.DataFrame(
        {
            "id": ["1", "1", "1"],
            "source": ["fred", "fred", "acled"],
            "freeze_datetime": ["2026-01-01", "2026-02-01", "2026-01-01"],
            "resolution_date": ["2026-01-31", "2026-02-28", "2026-01-31"],
            "outcome": [0, 1, 1],
            "p_h": [0.5, 0.5, 0.5],
            "p_he": [0.2, 0.6, 0.8],
        }
    )
    rows.to_csv(paths[0], index=False)
    rows.iloc[::-1].to_csv(paths[1], index=False)
    return paths


def test_pairing_accepts_reordered_rows_and_recurring_ids(runs):
    df = ar.read_runs(runs)
    assert df["model"].tolist() == ["haiku"] * 3 + ["opus"] * 3
    assert df["outcome"].tolist() == [0, 1, 1, 1, 1, 0]


def test_reject_same_filename_in_different_directories(tmp_path):
    with pytest.raises(SystemExit, match="share a file name"):
        ar.read_runs([tmp_path / model / "results.csv" for model in ("haiku", "opus")])


@pytest.mark.parametrize(
    "column,value,error",
    [
        ("id", "01", "different questions"),
        ("source", "dbnomics", "different questions"),
        ("freeze_datetime", "2026-01-02", "different questions"),
        ("outcome", 0, "disagree on outcome"),
        ("resolution_date", "2026-01-30", "disagree on resolution_date"),
    ],
)
def test_reject_mismatched_runs(runs, column, value, error):
    df = pd.read_csv(runs[1], dtype={"id": str})
    df.loc[0, column] = value
    df.to_csv(runs[1], index=False)
    with pytest.raises(SystemExit, match=error):
        ar.read_runs(runs)


def test_reject_duplicate_keys_even_in_first_run(runs):
    df = pd.read_csv(runs[0])
    pd.concat([df, df.iloc[:1]]).to_csv(runs[0], index=False)
    with pytest.raises(SystemExit, match="duplicate question"):
        ar.read_runs(runs)


@pytest.mark.parametrize("script,options", [(ar, []), (ar, ["--drop-maybe-settled"]), (h_power, [])])
def test_reject_missing_moves_after_exclusions(runs, monkeypatch, script, options):
    df = pd.read_csv(runs[1])
    df["p_he"] = df["p_h"]
    if options:  # Only the ACLED row moves, and the filter removes it from both runs.
        df.loc[df.source == "acled", "p_he"] = 0.8
    df.to_csv(runs[1], index=False)
    monkeypatch.setattr(sys, "argv", [script.__name__, *map(str, runs), *options])
    with pytest.raises(SystemExit, match="opus has no moved forecasts"):
        script.main()


def test_joint_gap_ignores_resample_missing_a_model():
    p = np.full(4, 0.5)
    q = np.array([0.6, 0.7, 0.8, 0.9])
    model = np.zeros(4)
    cols = ((q - p) ** 2, model, p, q, np.ones(4), model)
    assert np.isfinite(ar.gap(ar.brier_share, 2, 1)(*cols))
    assert np.isnan(ar.gap(ar.brier_share, 2, 2)(*cols))
