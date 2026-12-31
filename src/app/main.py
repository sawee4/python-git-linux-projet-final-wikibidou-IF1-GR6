"""MarketPulse dashboard: Nvidia and JPMorgan compared with the S&P 500.

The data and the formulas come from src.data and src.analytics.
"""

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, State, dcc, html

from src.analytics.alignment import align_series
from src.analytics.performance import (
    base_100,
    cumulative_performance,
    relative_performance,
)
from src.analytics.period import select_period
from src.data.yahoo import DataUnavailableError, fetch_prices

BENCHMARK = "^GSPC"
NAMES = {"^GSPC": "S&P 500", "NVDA": "Nvidia", "JPM": "JPMorgan Chase"}
PERIODS = (1, 3, 6, 12)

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
    """Build one performance indicator card."""
    return html.Div(
        [html.Div(label), html.Strong(value, style={"fontSize": "24px"})],
        style=CARD_STYLE,
    )


def build_content(prices, removed_dates):
    """Return the indicators and chart for the selected prices."""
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

    period_removed_dates = [date for date in removed_dates if first <= date <= last]
    if period_removed_dates:
        days = ", ".join(f"{date:%Y-%m-%d}" for date in period_removed_dates)
        content.append(html.P(f"Dates removed because a price is missing: {days}"))

    return content


def serialize_prices(prices, removed_dates):
    """Prepare aligned prices for storage in the Dash page."""
    records = prices.rename_axis("date").reset_index()
    records["date"] = records["date"].dt.strftime("%Y-%m-%d")

    return {
        "prices": records.to_dict("records"),
        "removed_dates": [
            pd.Timestamp(date).strftime("%Y-%m-%d") for date in removed_dates
        ],
    }


def build_period_content(stored_data, months):
    """Build the dashboard content for the selected period."""
    if not stored_data:
        return [html.P("Financial data is currently unavailable.", role="alert")]

    if "error" in stored_data:
        return [html.P(f"Data unavailable: {stored_data['error']}", role="alert")]

    try:
        prices = pd.DataFrame(stored_data["prices"])
        prices["date"] = pd.to_datetime(prices["date"])
        prices = prices.set_index("date")

        removed_dates = pd.to_datetime(stored_data["removed_dates"])

        selected_prices = select_period(prices, months)
        return build_content(selected_prices, removed_dates)

    except (ValueError, KeyError, TypeError) as error:
        return [
            html.P(
                f"Unable to display the selected period: {error}",
                role="alert",
            )
        ]


def build_layout():
    """Build the page and load market data once."""
    try:
        prices, removed_dates = align_series(fetch_prices())
        stored_data = serialize_prices(prices, removed_dates)
    except (DataUnavailableError, ValueError) as error:
        stored_data = {"error": str(error)}

    initial_content = build_period_content(stored_data, 12)

    return html.Main(
        [
            html.H1("MarketPulse"),
            html.P("Benchmark: S&P 500. Instruments: Nvidia, JPMorgan Chase."),
            html.P(
                "Source: Yahoo Finance. Frequency: daily. "
                "Close prices in USD, adjusted for splits, without dividends."
            ),
            html.Label("Select comparison period:", htmlFor="period-selector"),
            dcc.Dropdown(
                id="period-selector",
                options=[
                    {"label": f"{months} month(s)", "value": months}
                    for months in PERIODS
                ],
                value=12,
                clearable=False,
            ),
            dcc.Store(
                id="aligned-prices-store",
                data=stored_data,
                storage_type="memory",
            ),
            html.Div(initial_content, id="dashboard-content"),
        ],
        style={"maxWidth": "1000px", "margin": "auto", "fontFamily": "sans-serif"},
    )


app = Dash(__name__, suppress_callback_exceptions=True)
app.layout = build_layout


@app.callback(
    Output("dashboard-content", "children"),
    Input("period-selector", "value"),
    State("aligned-prices-store", "data"),
)
def update_dashboard(months, stored_data):
    """Update indicators and chart without downloading prices again."""
    return build_period_content(stored_data, months)


if __name__ == "__main__":
    app.run(debug=True)
