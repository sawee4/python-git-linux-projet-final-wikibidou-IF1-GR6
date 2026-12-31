"""MarketPulse dashboard: Nvidia and JPMorgan compared with the S&P 500.

The data and the formulas come from src.data and src.analytics.
"""

import plotly.graph_objects as go
from dash import Dash, dcc, html

from src.analytics.alignment import align_series
from src.analytics.performance import (
    base_100,
    cumulative_performance,
    relative_performance,
)
from src.data.yahoo import DataUnavailableError, fetch_prices

BENCHMARK = "^GSPC"
NAMES = {"^GSPC": "S&P 500", "NVDA": "Nvidia", "JPM": "JPMorgan Chase"}

CARD_STYLE = {
    "border": "1px solid #ddd",
    "borderRadius": "8px",
    "padding": "12px 20px",
    "minWidth": "180px",
}
ROW_STYLE = {"display": "flex", "gap": "16px", "flexWrap": "wrap"}


def build_figure(prices):
    """Return the base 100 chart of the aligned prices."""
    rebased = base_100(prices)
    figure = go.Figure()
    for ticker in rebased.columns:
        figure.add_scatter(x=rebased.index, y=rebased[ticker], name=NAMES[ticker])
    figure.update_layout(
        title="Price rebased to 100",
        xaxis_title="Date",
        yaxis_title="Base 100",
        legend_title="Series",
        hovermode="x unified",
    )
    return figure


def build_card(label, value):
    return html.Div(
        [html.Div(label), html.Strong(value, style={"fontSize": "24px"})],
        style=CARD_STYLE,
    )


def build_content(prices, removed_dates):
    """Return the indicators and the chart for the aligned prices."""
    total = cumulative_performance(prices).iloc[-1]
    gaps = relative_performance(prices, BENCHMARK)
    first, last = prices.index[0], prices.index[-1]

    content = [
        html.P(f"Period shown: {first:%Y-%m-%d} to {last:%Y-%m-%d}"),
        html.H2("Performance over the period"),
        html.Div(
            [build_card(NAMES[t], f"{total[t]:+.1f} %") for t in prices.columns],
            style=ROW_STYLE,
        ),
        html.H2("Gap with the S&P 500"),
        html.Div(
            [build_card(NAMES[t], f"{gap:+.1f} pts") for t, gap in gaps.items()],
            style=ROW_STYLE,
        ),
        dcc.Graph(figure=build_figure(prices)),
    ]
    if removed_dates:
        days = ", ".join(f"{date:%Y-%m-%d}" for date in removed_dates)
        content.append(html.P(f"Dates removed because a price is missing: {days}"))
    return content


def build_layout():
    """Build the page. Dash calls this on every page load."""
    try:
        prices, removed_dates = align_series(fetch_prices())
        content = build_content(prices, removed_dates)
    except (DataUnavailableError, ValueError) as error:
        content = [html.P(f"Data unavailable: {error}", role="alert")]

    return html.Main(
        [
            html.H1("MarketPulse"),
            html.P("Benchmark: S&P 500. Instruments: Nvidia, JPMorgan Chase."),
            html.P(
                "Source: Yahoo Finance. Period: one year. Frequency: daily. "
                "Close prices in USD, adjusted for splits, without dividends."
            ),
            *content,
        ],
        style={"maxWidth": "1000px", "margin": "auto", "fontFamily": "sans-serif"},
    )


app = Dash(__name__, suppress_callback_exceptions=True)
app.layout = build_layout

if __name__ == "__main__":
    app.run(debug=True)
