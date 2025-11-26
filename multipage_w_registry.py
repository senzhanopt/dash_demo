from dash import Dash, html, dcc
import dash

# Initialize app with multipage support
app = Dash(__name__, use_pages=True)
server = app.server

app.layout = html.Div([
    html.H1("Multipage Dash Example"),
    
    # Navigation links
    html.Div([
        dcc.Link("Home | ", href="/"),
        dcc.Link("Analysis", href="/analysis")
    ]),
    
    html.Hr(),
    
    # Page content placeholder
    dash.page_container
])

if __name__ == "__main__":
    app.run(debug=True)