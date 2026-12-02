# Copyright (c) Mike Kipnis - RiskFolio - Dashboard
import json
import os

import dash
import dash_bootstrap_components as dbc
import dash_ag_grid as dag
import pandas as pd
from dash_bootstrap_templates import load_figure_template
from dash import html, dcc, Input, Output

from components.GraphPanel import GraphPanel
from components.OptimizationParamPanel import OptimizationParamPanel
from components.WeightsPanel import WeightsPanel
from components.PortfolioPanel import PortfolioPanel
from components.ReturnsPanel import ReturnsPanel
from components.RiskMeasuresPanel import RiskMeasuresPanel
from components.ControlPanel import ControlPanel

import reports.portfolio_optimization as portfolio_optimization
from reports.portfolio_optimization import create_portfolio_optimization_snapshot

# =============================
# Dash App Initialization
# =============================
app = dash.Dash(
    __name__,
    title="Riskfolio - Dashboard",
    external_stylesheets=[dag.themes.BASE, dag.themes.BALHAM, dbc.themes.SUPERHERO],
    eager_loading=True
)

# Load Plotly template
load_figure_template("sandstone_dark")

server = app.server  # Gunicorn expects this

# Paths to assets folders
ASSETS_FOLDER = "assets"

# Dynamically include all CSS files
asset_files = [
    f for f in os.listdir(ASSETS_FOLDER) if f.endswith(".css")
]

# Instantiate your analytics layout
portfolio_panel = PortfolioPanel(app)
returns_panel = ReturnsPanel(app)
frontier_panel = GraphPanel(app, graph_id='frontier-chart', title='Portfolio Allocation')
frontier_area_panel = GraphPanel(app, graph_id='frontier-area-chart', title='Portfolio Allocation')
weight_comparison_panel = GraphPanel(app, graph_id='risk-measures-bar', title='Portfolio Allocation')
risk_measures_panel = RiskMeasuresPanel(app)
control_panel = ControlPanel(app)
optimization_panel = OptimizationParamPanel(app, "optimization-params-id")
weights_panel = WeightsPanel(app)
allocation_chart_panel = GraphPanel(app, graph_id='port-alloc', title='Portfolio Allocation')

# Wrap layout to include all CSS assets explicitly
app.layout = html.Div(
    [
        # Dynamically add all CSS files with cache-busting
        *[html.Link(href=app.get_asset_url(f) + "?v=2", rel="stylesheet") for f in asset_files],

        dbc.Navbar(
            dbc.Container(
                [
                    dbc.NavbarBrand("Riskfolio - Optimization", href="#", className="navbar-brand-custom"),
                    html.Div(
                        [
                            control_panel.layout()
                        ],
                        className="d-flex align-items-center",
                    ),
                ],
                fluid=True,
            ),
            className="custom-navbar",
        ),

        html.Div(id="error-banner"),
        html.Hr(className="divider"),

        dbc.Accordion(
            [
                dbc.AccordionItem(
                    dbc.Row(
                        [
                dbc.Col(
                    portfolio_panel.layout(),
                    width=2,  # ~16.7%
                ),
                dbc.Col(
                    returns_panel.layout(),
                    width=10,  # ~83.3%
                ),
            ],
                        className="g-2",
                    ),
                    title="Portfolio and Returns",
                    item_id="returns",
                ),

                dbc.AccordionItem(
                    dbc.Row(
                        [
                dbc.Col(
                    optimization_panel.layout(),
                ),

                dbc.Col(
                    weights_panel.layout(),
                ),

                dbc.Col(
                    allocation_chart_panel.layout(),
                ),
            ],
                        className="g-2",
                    ),
                    title = "Portfolio Optimization",
                    item_id = "portfolio-optimization",
                ),

                dbc.AccordionItem(
                    dbc.Row(
                    [
                dbc.Col(
                    frontier_panel.layout(),
                    width=6,
                ),
                dbc.Col(
                    frontier_area_panel.layout(),
                    width=6,
                ),
            ],
                    className="g-2",
                    ),
                    title="Portfolio Efficient Frontier",
                    item_id="portfolio-efficient-frontier",
                ),

                dbc.AccordionItem(
                    dbc.Row(
                        [
                dbc.Col(
                    weight_comparison_panel.layout(),
                    width=6,
                ),
                dbc.Col(
                    risk_measures_panel.layout(),
                    width=6,
                ),
            ],
                        className="g-2",
                    ),
                    title="Risk Measures",
                    item_id="portfolio-risk-measures",

                ),

                ]),

        dcc.Store(id="timeseries-range-rfr"),
        dcc.Store(id="port-weights"),
        dcc.Store(id="portfolio-components"),
        dcc.Store(id="historical-portfolio-returns"),
        dcc.Store(id="portfolio-returns"),
        dcc.Store(id="optimization-params-id"),
        dcc.Store(id="portfolio-returns-matrix", storage_type="memory"),
        dcc.Store(id="risk-measures"),
        dcc.Interval(id="startup", n_intervals=0, max_intervals=1),
    ]
)


# =============================
# Callbacks
# =============================
@app.callback(
    Output("portfolio-components", "data"),
    Output("historical-portfolio-returns", "data"),
    Output("timeseries-start-id", "date"),
    Output("timeseries-end-id", "date"),
    Input("startup", "n_intervals"),
)
def setup_dashboard(_):
    debug_messages = []
    port_opt = {}
    portfolio_return_json = None
    min_date = max_date = None

    try:

        with open("data/portfolio_components.json", "r") as sector_file:
            portfolio_components = json.load(sector_file)

        with open("data/hist_prices.json", "r") as hist_price_file:
            hist_prices = json.load(hist_price_file)

        historical_portfolio_returns, min_date, max_date = portfolio_optimization.transform_hist_prices_to_returns(hist_prices)

        print(str(min_date) + " - " + str(max_date))

        portfolio_return_json = portfolio_optimization.returns_to_json(historical_portfolio_returns)

    except Exception as e:
        print(str(e))
        debug_messages.append(f"Error: {str(e)}")

    return (
            portfolio_components,
            portfolio_return_json,
            min_date, max_date,
    )

@app.callback(
    Output("portfolio-returns", "data"),
    Output("port-weights", "data"),
    Output("port-alloc", "figure"),
    Output("frontier-chart", "figure"),
    Output("frontier-area-chart", "figure"),
    Output("risk-measures", "data"),
    Output("risk-measures-bar", "figure"),
    Input("historical-portfolio-returns", "data"),
    Input("timeseries-range-rfr", "data"),
    Input("optimization-params-id", "data"),
)
def optimize_portfolio(historical_portfolio_returns_json, timeseries_range_rfr, optimization_params):

    if not historical_portfolio_returns_json or not timeseries_range_rfr or not optimization_params:
        raise dash.exceptions.PreventUpdate

    print(f"Model: {optimization_params}")

    risk_free_rate = timeseries_range_rfr['risk_free_rate']

    returns = portfolio_optimization.json_to_returns(historical_portfolio_returns_json)

    daily_rf = (1 + risk_free_rate/100.0) ** (1 / 252) - 1

    start_date = pd.to_datetime(timeseries_range_rfr['start_date'])
    end_date = pd.to_datetime(timeseries_range_rfr['end_date'])

    returns = returns.loc[
        (returns.index >= start_date) &
        (returns.index <= end_date)

    ]

    portfolio, weights = portfolio_optimization.get_portfolio_weights( model=optimization_params['model'],
                                                            risk_measure=optimization_params['rm'],
                                                            obj=optimization_params['obj'],
                                                            returns=returns, risk_free_rate=daily_rf)

    portfolio_optimization_snapshot = create_portfolio_optimization_snapshot(port=portfolio, weights=weights,
                                           model=optimization_params['model'],
                                           risk_measure=optimization_params['rm'],
                                           risk_free_rate=daily_rf
                                           )


    portfolio_risk_measures = portfolio_optimization.get_risk_measures(port=portfolio,
                                                                       model=optimization_params['model'],
                                                                       obj=optimization_params['obj'],
                                                                       risk_free_rate=daily_rf
                                                                       )

    portfolio_returns_json = portfolio_optimization.returns_to_json(returns)

    return (
            portfolio_returns_json,
            weights.to_dict().get('weights',{}),
            portfolio_optimization_snapshot['allocation-chart'],
            portfolio_optimization_snapshot['frontier-chart'],
            portfolio_optimization_snapshot['frontier-area-chart'],
            portfolio_risk_measures['risk-measures'],
            portfolio_risk_measures['risk-measures-chart'],
            )


# =============================
# Local Development
# =============================
if __name__ == "__main__":
    host = os.getenv("DASH_HOST", "127.0.0.1")
    port = int(os.getenv("DASH_PORT", "8050"))
    debug = os.getenv("DASH_DEBUG", "true").lower() == "true"

    app.run(host=host, port=port, debug=debug)