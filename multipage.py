from dash import Dash, html, dcc, Input, Output
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px

# Sample data
df = pd.DataFrame({
    "Country": ["USA", "Canada", "Germany", "France"],
    "Population": [300, 35, 80, 67],
    "LifeExp": [78.5, 82.3, 80.2, 81.0],
    "GDP": [60000, 45000, 50000, 48000]
})

# Initialize Dash app
app = Dash(__name__)
server = app.server  # expose Flask server for deployment

# Layout for Home page
home_layout = html.Div([
    html.H2("Home Page: Country Table"),
    dag.AgGrid(
        rowData=df.to_dict("records"),
        columnDefs=[{"field": c} for c in df.columns],
        style={"height": "300px"}
    )
])

# Layout for Analysis page
analysis_layout = html.Div([
    html.H2("Analysis Page: Life Expectancy Graph"),
    html.Label("Minimum Population:"),
    dcc.Slider(
        min=0, max=300, step=10, value=0,
        marks={0: "0", 100: "100", 200: "200", 300: "300"},
        id="pop-slider"
    ),
    dcc.Graph(id="life-exp-graph")
])

# Main app layout with navigation
app.layout = html.Div([
    html.H1("Multipage Dash in Single File"),
    html.Div([
        dcc.Link("Home | ", href="/"),
        dcc.Link("Analysis", href="/analysis")
    ]),
    html.Hr(),
    dcc.Location(id="url", refresh=False),  # keeps track of current URL
    html.Div(id="page-content")  # placeholder for page content
])

# Callback to switch pages based on URL
@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname")
)
def display_page(pathname):
    if pathname == "/analysis":
        return analysis_layout
    else:  # default to home
        return home_layout

# Callback for updating the analysis graph
@app.callback(
    Output("life-exp-graph", "figure"),
    Input("pop-slider", "value")
)
def update_graph(min_pop):
    filtered = df[df["Population"] >= min_pop]
    fig = px.bar(filtered, x="Country", y="LifeExp",
                 color="Country",
                 title=f"Life Expectancy (Population ≥ {min_pop})")
    return fig

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
