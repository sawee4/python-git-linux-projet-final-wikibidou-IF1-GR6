"""Download daily prices from Yahoo Finance in one common format.

Show the first and last date of each series with:
    python3 -m src.data.yahoo
"""

import sys

import pandas as pd
import yfinance as yf

# S&P 500 (benchmark), Nvidia, JPMorgan Chase
TICKERS = ("^GSPC", "NVDA", "JPM")
COLUMNS = ["date", "ticker", "close"]


class DataUnavailableError(Exception):
    """Raised when Yahoo Finance does not return usable prices."""


def fetch_ticker(ticker, period="1y"):
    """Return the daily closes of one ticker with columns date, ticker, close.

    auto_adjust=False keeps the "Close" column, which is adjusted for splits
    but not for dividends, so that stocks are comparable with ^GSPC.
    """
    try:
        history = yf.Ticker(ticker).history(
            period=period, interval="1d", auto_adjust=False
        )
    except Exception as error:
        # yfinance raises many error types (network, rate limit, ticker...)
        raise DataUnavailableError(
            f"Yahoo Finance is unavailable for {ticker}: {error}"
        ) from error

    if history is None or history.empty or history["Close"].isna().all():
        raise DataUnavailableError(f"Yahoo Finance returned no prices for {ticker}")

    # Keep the trading day only: drop the time zone and the time
    dates = pd.DatetimeIndex(history.index).tz_localize(None).normalize()
    return pd.DataFrame(
        {"date": dates, "ticker": ticker, "close": history["Close"].to_numpy()},
        columns=COLUMNS,
    )


def fetch_prices(tickers=TICKERS, period="1y"):
    """Return the daily closes of all tickers in a single table.

    Dates are not aligned here: each ticker keeps its own trading days.
    """
    return pd.concat(
        [fetch_ticker(ticker, period) for ticker in tickers], ignore_index=True
    )


def summarize_dates(prices):
    """Return the first date, last date and number of rows of each ticker."""
    return prices.groupby("ticker", sort=False)["date"].agg(["min", "max", "count"])


def main():
    """Print the first and last date of each series."""
    try:
        prices = fetch_prices()
    except DataUnavailableError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    for ticker, row in summarize_dates(prices).iterrows():
        print(
            f"{ticker}: {row['min']:%Y-%m-%d} -> {row['max']:%Y-%m-%d} "
            f"({row['count']} days)"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
