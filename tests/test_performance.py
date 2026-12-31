"""Expected values are computed by hand from the small table below."""

import pandas as pd
import pytest

from src.analytics.performance import (
    base_100,
    cumulative_performance,
    daily_returns,
    relative_performance,
)


@pytest.fixture
def prices():
    return pd.DataFrame(
        {"^GSPC": [100, 110, 121], "NVDA": [50, 60, 75], "JPM": [200, 190, 209]},
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"]),
    )


def test_daily_returns(prices):
    result = daily_returns(prices)

    assert len(result) == 2
    assert result["^GSPC"].tolist() == pytest.approx([10, 10])
    assert result["NVDA"].tolist() == pytest.approx([20, 25])
    assert result["JPM"].tolist() == pytest.approx([-5, 10])


def test_cumulative_performance(prices):
    result = cumulative_performance(prices)

    assert result.iloc[0].tolist() == [0, 0, 0]
    assert result.iloc[-1].tolist() == pytest.approx([21, 50, 4.5])


def test_base_100_starts_at_100(prices):
    result = base_100(prices)

    assert result.iloc[0].tolist() == [100, 100, 100]
    assert result.iloc[-1].tolist() == pytest.approx([121, 150, 104.5])


def test_relative_performance(prices):
    result = relative_performance(prices, "^GSPC")

    assert result.to_dict() == pytest.approx({"NVDA": 29, "JPM": -16.5})


@pytest.mark.parametrize("function", [daily_returns, cumulative_performance, base_100])
def test_empty_prices_raise_an_error(function):
    with pytest.raises(ValueError, match="No prices"):
        function(pd.DataFrame())


@pytest.mark.parametrize("bad_price", [0, -1, None])
def test_invalid_first_price_raises_an_error(prices, bad_price):
    broken = prices.astype(float)
    broken.iloc[0, 1] = bad_price

    with pytest.raises(ValueError, match="positive"):
        base_100(broken)
