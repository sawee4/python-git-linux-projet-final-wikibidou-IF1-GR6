"""Select a period from aligned financial price series."""

import pandas as pd

SUPPORTED_PERIODS = (1, 3, 6, 12)


def select_period(data: pd.DataFrame, months: int) -> pd.DataFrame:
    """Return aligned financial data for the selected number of months."""
    if months not in SUPPORTED_PERIODS:
        raise ValueError("Period must be 1, 3, 6 or 12 months.")

    if data.empty:
        raise ValueError("No financial data is available.")

    if not isinstance(data.index, pd.DatetimeIndex):
        raise ValueError("Financial data must use dates as its index.")

    if data.index.hasnans:
        raise ValueError("Financial data contains invalid dates.")

    if data.index.has_duplicates:
        raise ValueError("Financial data contains duplicate dates.")

    if data.isna().any().any():
        raise ValueError("Financial data is incomplete. Some values are missing.")

    sorted_data = data.sort_index()
    end_date = sorted_data.index.max()
    start_date = end_date - pd.DateOffset(months=months)

    selected_data = sorted_data.loc[sorted_data.index >= start_date].copy()

    if selected_data.empty:
        raise ValueError(f"No data is available for the last {months} months.")

    return selected_data
