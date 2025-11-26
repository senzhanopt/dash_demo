from dash import html, dcc, Input, Output, callback, register_page
import plotly.express as px
import pandas as pd

# Register page with URL "/analysis"
register_page(__name__, path="/analysis", title="Analysis Page")

# Sample data
df = pd.DataFrame({
    "Country": ["USA", "Canada", "Germany", "France"],
    "Population": [300, 35, 80, 67],
    "LifeExp": [78.5, 82.3, 80.2, 81.0],
    "GDP": [60000, 45000, 50000, 48000]
})

layout = html.Div([
    html.H2("Analysis Page: Life Expectancy Graph"),
    
    # Slider to filter by minimum population
    html.Label("Minimum Population:"),
    dcc.Slider(
        min=0, max=300, step=10, value=0,
        marks={0:"0", 100:"100", 200:"200", 300:"300"},
        id="pop-slider"
    ),
    
    # Graph
    dcc.Graph(id="life-exp-graph")
])

# Callback to update graph based on slider
@callback(
    Output("life-exp-graph", "figure"),
    Input("pop-slider", "value")
)
def update_graph(min_pop):
    filtered = df[df["Population"] >= min_pop]
    fig = px.bar(filtered, x="Country", y="LifeExp", color="Country", title=f"Life Expectancy (Population ≥ {min_pop})")
    return fig
