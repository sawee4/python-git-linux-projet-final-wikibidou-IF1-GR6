
import pandas as pd
import pytest

from src.analytics.alignment import align_series


def test_align_series_keeps_common_dates():
    data = pd.DataFrame(
        {
            "date": [
                "2026-01-02",
                "2026-01-01",
                "2026-01-02",
                "2026-01-01",
                "2026-01-02",
                "2026-01-01",
            ],
            "ticker": ["NVDA", "NVDA", "JPM", "JPM", "^GSPC", "^GSPC"],
            "close": [102, 101, 202, 201, 302, 301],
        }
    )

    aligned, removed_dates = align_series(data)

    assert list(aligned.columns) == ["^GSPC", "NVDA", "JPM"]
    assert len(aligned) == 2
    assert aligned.index.is_monotonic_increasing
    assert aligned.index.is_unique
    assert not aligned.isna().any().any()
    assert removed_dates == []


def test_align_series_reports_removed_dates():
    data = pd.DataFrame(
        {
            "date": [
                "2026-01-01",
                "2026-01-02",
                "2026-01-01",
                "2026-01-01",
                "2026-01-02",
            ],
            "ticker": ["^GSPC", "^GSPC", "NVDA", "JPM", "JPM"],
            "close": [100, 101, 200, 300, 301],
        }
    )

    aligned, removed_dates = align_series(data)

    assert len(aligned) == 1
    assert aligned.index[0] == pd.Timestamp("2026-01-01")
    assert removed_dates == [pd.Timestamp("2026-01-02")]


def test_align_series_rejects_duplicate_dates():
    data = pd.DataFrame(
        {
            "date": ["2026-01-01", "2026-01-01", "2026-01-01",
                     "2026-01-01"],
            "ticker": ["^GSPC", "NVDA", "NVDA", "JPM"],
            "close": [100, 200, 201, 300],
        }
    )

    with pytest.raises(ValueError, match="duplicate dates"):
        align_series(data)


def test_align_series_rejects_no_common_dates():
    data = pd.DataFrame(
        {
            "date": ["2026-01-01", "2026-01-02", "2026-01-03"],
            "ticker": ["^GSPC", "NVDA", "JPM"],
            "close": [100, 200, 300],
        }
    )

    with pytest.raises(ValueError, match="No common dates"):
        align_series(data)


def test_align_series_rejects_missing_columns():
    data = pd.DataFrame(
        {
            "date": ["2026-01-01"],
            "ticker": ["^GSPC"],
        }
    )

    with pytest.raises(ValueError, match="date, ticker and close"):
        align_series(data)


def test_align_series_rejects_missing_ticker():
    data = pd.DataFrame(
        {
            "date": ["2026-01-01", "2026-01-01"],
            "ticker": ["^GSPC", "NVDA"],
            "close": [100, 200],
        }
    )

    with pytest.raises(ValueError, match="exactly these tickers"):
        align_series(data)
