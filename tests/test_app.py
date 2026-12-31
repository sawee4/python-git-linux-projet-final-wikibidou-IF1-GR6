"""Offline tests: the download is always replaced by local data."""

from pathlib import Path

import pandas as pd
import pytest

from src.app import main

SAMPLE_PATH = Path(__file__).parent / "data" / "sample_prices.csv"


@pytest.fixture
def sample():
    return pd.read_csv(SAMPLE_PATH, comment="#", parse_dates=["date"])


def test_app_has_layout():
    assert main.app.layout is not None


def test_page_shows_indicators_and_chart(monkeypatch, sample):
    monkeypatch.setattr(main, "fetch_prices", lambda: sample)

    page = str(main.build_layout())

    for text in ["+3.0 %", "+10.0 %", "+7.0 pts", "+0.0 pts", "Graph("]:
        assert text in page


def test_chart_has_three_series_starting_at_100(sample):
    prices, _ = main.align_series(sample)

    figure = main.build_figure(prices)

    assert [trace.name for trace in figure.data] == [
        "S&P 500",
        "Nvidia",
        "JPMorgan Chase",
    ]
    assert [trace.y[0] for trace in figure.data] == [100, 100, 100]


def test_page_reports_unavailable_data(monkeypatch):
    def fail():
        raise main.DataUnavailableError("no internet")

    monkeypatch.setattr(main, "fetch_prices", fail)

    assert "Data unavailable: no internet" in str(main.build_layout())
