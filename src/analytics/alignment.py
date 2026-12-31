
import pandas as pd

EXPECTED_TICKERS = ["^GSPC", "NVDA", "JPM"]


def align_series(data: pd.DataFrame) -> tuple[pd.DataFrame, list[pd.Timestamp]]:
    """Align financial series on common dates and report removed dates."""

    required_columns = {"date", "ticker", "close"}

    if not required_columns.issubset(data.columns):
        raise ValueError(
            "Input data must contain date, ticker and close columns."
        )

    if data.empty:
        raise ValueError("Input data is empty.")

    data = data.copy()
    data["date"] = pd.to_datetime(data["date"])

    if data.duplicated(subset=["date", "ticker"]).any():
        raise ValueError(
            "Input data contains duplicate dates for the same ticker."
        )

    available_tickers = set(data["ticker"].unique())

    if available_tickers != set(EXPECTED_TICKERS):
        raise ValueError(
            "Input data must contain exactly these tickers: "
            "^GSPC, NVDA and JPM."
        )

    all_dates = sorted(data["date"].unique())

    aligned = data.pivot(
        index="date",
        columns="ticker",
        values="close",
    )

    aligned = aligned.reindex(columns=EXPECTED_TICKERS)

    aligned = aligned.dropna()
    aligned = aligned.sort_index()

    if aligned.empty:
        raise ValueError("No common dates found between the series.")

    common_dates = set(aligned.index)
    removed_dates = [
        pd.Timestamp(date)
        for date in all_dates
        if date not in common_dates
    ]

    return aligned, removed_dates
