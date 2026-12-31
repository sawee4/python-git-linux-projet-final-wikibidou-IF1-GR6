"""Offline tests: Yahoo Finance is always replaced by the local sample."""

from pathlib import Path

import pandas as pd
import pytest

from src.data import yahoo

SAMPLE_PATH = Path(__file__).parent / "data" / "sample_prices.csv"


@pytest.fixture
def sample():
    return pd.read_csv(SAMPLE_PATH, comment="#", parse_dates=["date"])


@pytest.fixture
def calls(monkeypatch, sample):
    """Replace yfinance with the sample and record the options it receives."""
    received = []

    class FakeTicker:
        def __init__(self, ticker):
            self.ticker = ticker

        def history(self, **options):
            received.append(options)
            rows = sample[sample["ticker"] == self.ticker]
            index = pd.DatetimeIndex(rows["date"]).tz_localize("America/New_York")
            closes = rows["close"].to_numpy()
            # "Adj Close" differs so that using the wrong column is detected
            return pd.DataFrame(
                {"Close": closes, "Adj Close": closes * 0.9}, index=index
            )

    monkeypatch.setattr(yahoo.yf, "Ticker", FakeTicker)
    return received


def replace_history(monkeypatch, history):
    class FakeTicker:
        def __init__(self, ticker):
            pass

    FakeTicker.history = history
    monkeypatch.setattr(yahoo.yf, "Ticker", FakeTicker)


def test_all_series_share_the_same_format(calls, sample):
    prices = yahoo.fetch_prices()

    assert list(prices.columns) == ["date", "ticker", "close"]
    assert list(prices["ticker"].unique()) == ["^GSPC", "NVDA", "JPM"]
    assert prices["date"].dt.tz is None
    assert prices["date"].tolist() == sample["date"].tolist()
    assert prices["close"].tolist() == sample["close"].tolist()


def test_requests_one_year_of_daily_prices_without_dividends(calls):
    yahoo.fetch_prices()

    assert len(calls) == 3
    for options in calls:
        assert options["period"] == "1y"
        assert options["interval"] == "1d"
        assert options["auto_adjust"] is False


def test_network_failure_raises_a_clear_error(monkeypatch):
    def history(self, **options):
        raise ConnectionError("no internet")

    replace_history(monkeypatch, history)

    with pytest.raises(yahoo.DataUnavailableError, match="unavailable for NVDA"):
        yahoo.fetch_ticker("NVDA")


@pytest.mark.parametrize(
    "empty", [pd.DataFrame(), pd.DataFrame({"Close": [float("nan")]})]
)
def test_empty_series_raises_a_clear_error(monkeypatch, empty):
    replace_history(monkeypatch, lambda self, **options: empty)

    with pytest.raises(yahoo.DataUnavailableError, match="no prices for JPM"):
        yahoo.fetch_ticker("JPM")


def test_command_prints_first_and_last_dates(calls, capsys):
    assert yahoo.main() == 0

    assert capsys.readouterr().out.splitlines() == [
        "^GSPC: 2026-01-05 -> 2026-01-09 (5 days)",
        "NVDA: 2026-01-05 -> 2026-01-09 (5 days)",
        "JPM: 2026-01-05 -> 2026-01-09 (5 days)",
    ]


def test_command_reports_an_error(monkeypatch, capsys):
    replace_history(monkeypatch, lambda self, **options: pd.DataFrame())

    assert yahoo.main() == 1
    assert "no prices for ^GSPC" in capsys.readouterr().err
