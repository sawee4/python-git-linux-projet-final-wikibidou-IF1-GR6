from dash import Dash, html

# Creation of the Dash application
app = Dash(__name__)

# Première interface de MarketPulse
app.layout = html.Main(
    [
        html.H1("MarketPulse"),
        html.P("Welcome to our financial dashboard."),
        html.P("Final project Python - IF1 Group 6"),
    ]
)

# Run the application
if __name__ == "__main__":
    app.run(debug=True)
