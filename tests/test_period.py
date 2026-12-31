import pandas as pd
import pytest

from src.analytics.period import select_period


@pytest.fixture
def sample_prices():
    dates = pd.date_range("2025-01-01", periods=13, freq="MS")
    return pd.DataFrame(
        {
            "^GSPC": range(100, 113),
            "NVDA": range(200, 213),
            "JPM": range(300, 313),
        },
        index=dates,
    )


def test_select_period_keeps_requested_months(sample_prices):
    result = select_period(sample_prices, 3)

    assert result.index.min() == pd.Timestamp("2025-10-01")
    assert result.index.max() == pd.Timestamp("2026-01-01")
    assert len(result) == 4


@pytest.mark.parametrize("months", [1, 3, 6, 12])
def test_select_period_accepts_supported_periods(sample_prices, months):
    result = select_period(sample_prices, months)

    assert not result.empty
    assert result.index.is_monotonic_increasing


def test_select_period_rejects_unsupported_period(sample_prices):
    with pytest.raises(ValueError, match="1, 3, 6 or 12"):
        select_period(sample_prices, 2)


def test_select_period_rejects_empty_data():
    data = pd.DataFrame(index=pd.DatetimeIndex([]))

    with pytest.raises(ValueError, match="No financial data"):
        select_period(data, 3)


def test_select_period_rejects_non_datetime_index():
    data = pd.DataFrame({"NVDA": [100, 110]}, index=[1, 2])

    with pytest.raises(ValueError, match="dates as its index"):
        select_period(data, 3)


def test_select_period_rejects_duplicate_dates():
    dates = pd.to_datetime(["2025-01-01", "2025-01-01"])
    data = pd.DataFrame({"NVDA": [100, 110]}, index=dates)

    with pytest.raises(ValueError, match="duplicate dates"):
        select_period(data, 3)


def test_select_period_rejects_missing_values():
    dates = pd.date_range("2025-01-01", periods=2)
    data = pd.DataFrame({"NVDA": [100, None]}, index=dates)

    with pytest.raises(ValueError, match="incomplete"):
        select_period(data, 3)


def test_select_period_sorts_dates(sample_prices):
    shuffled = sample_prices.sample(frac=1)

    result = select_period(shuffled, 3)

    assert result.index.is_monotonic_increasing
