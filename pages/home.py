from dash import html
import dash_ag_grid as dag
import pandas as pd
from dash import register_page

# Register page with URL "/"
register_page(__name__, path="/", title="Home Page")

# Sample data
df = pd.DataFrame({
    "Country": ["USA", "Canada", "Germany", "France"],
    "Population": [300, 35, 80, 67],
    "LifeExp": [78.5, 82.3, 80.2, 81.0]
})

layout = html.Div([
    html.H2("Home Page: Country Data Table"),
    dag.AgGrid(
        rowData=df.to_dict("records"),
        columnDefs=[{"field": c} for c in df.columns],
        style={"height": "300px"}
    )
])
