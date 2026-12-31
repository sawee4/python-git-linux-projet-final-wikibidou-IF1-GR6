"""Compare aligned price series.

Every function expects one row per date, sorted, and one column per ticker.
Results are in percent, except base_100.
"""


def _check_prices(prices):
    if prices.empty:
        raise ValueError("No prices to analyse")
    if not (prices > 0).all(axis=None):
        raise ValueError("Prices must be positive and without missing values")


def daily_returns(prices):
    """Return the change from one trading day to the next, in percent."""
    _check_prices(prices)
    return prices.pct_change().iloc[1:] * 100


def cumulative_performance(prices):
    """Return the change since the first date, in percent."""
    _check_prices(prices)
    return (prices / prices.iloc[0] - 1) * 100


def base_100(prices):
    """Return every series rescaled to start at 100."""
    _check_prices(prices)
    return prices / prices.iloc[0] * 100


def relative_performance(prices, benchmark):
    """Return each instrument's total performance minus the benchmark's, in points."""
    total = cumulative_performance(prices).iloc[-1]
    return total.drop(benchmark) - total[benchmark]
