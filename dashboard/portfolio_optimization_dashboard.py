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
from components.TimeframeRiskFreeRatePanel import TimeframeRiskFreeRatePanel

import reports.portfolio_optimization as portfolio_optimization
import utils.transform_utils as transform_utils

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
frontier_panel = GraphPanel(app, graph_id='frontier-chart')
frontier_area_panel = GraphPanel(app, graph_id='frontier-area-chart')
weight_comparison_panel = GraphPanel(app, graph_id='risk-measures-bar')
risk_measures_panel = RiskMeasuresPanel(app)
timeframe_rfr_panel = TimeframeRiskFreeRatePanel(app)
optimization_panel = OptimizationParamPanel(app, "optimization-params-id")
weights_panel = WeightsPanel(app)
allocation_chart_panel = GraphPanel(app, graph_id='port-alloc')

# Wrap layout to include all CSS assets explicitly
app.layout = html.Div(
    [
        # Dynamically add all CSS files with cache-busting
        *[html.Link(href=app.get_asset_url(f) + "?v=2", rel="stylesheet") for f in asset_files],

        dbc.Navbar(
            dbc.Container(
                [
                    html.Div(
                        [
                            dbc.NavbarBrand(
                                "Riskfolio - Optimization",
                                href="#",
                                className="navbar-brand-custom mb-0",
                            ),

                            html.Div(
                                [
                                    dbc.Spinner(size="sm", color="success"),
                                    html.Span("Optimizing...", className="ms-2"),
                                ],
                                id="optimization-loading",
                                className="align-items-center ms-3",
                                style={
                                    "display": "none",
                                    "color": "#00bc8c",
                                    "fontSize": "14px",
                                },
                            ),
                        ],
                        className="d-flex align-items-center",
                    ),

                    html.Div(
                        [
                            timeframe_rfr_panel.layout()
                        ],
                        className="d-flex align-items-center",
                    ),
                ],
                fluid=True,
            ),
            className="custom-navbar",
        ),

        # html.Hr(className="divider"),
        html.Div(id="error-banner"),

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
                    title="Portfolio Optimization",
                    item_id="portfolio-optimization",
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
                            ),
                            dbc.Col(
                                risk_measures_panel.layout(),
                            ),
                        ],
                        className="g-2",
                    ),
                    title="Risk Measures",
                    item_id="portfolio-risk-measures",

                ),
            ],
            id="main-accordion",
            always_open=True,
        ),

        # Support footer under accordion
        html.Div(
            [
                html.Div(
                    [
                        html.Span(
                            [
                                "Support: ",
                                html.A(
                                    "mike.kipnis@gmail.com",
                                    href="mailto:mike.kipnis@gmail.com",
                                    style={"color": "#CCCCCC"},
                                ),
                            ]
                        ),
                        html.A(
                            "https://riskfolio.alpharesearch.online",
                            href="https://riskfolio.alpharesearch.online",
                            target="_blank",
                            style={"color": "#CCCCCC"},
                        ),
                    ],
                    style={
                        "display": "flex",
                        "justifyContent": "space-between",
                        "alignItems": "center",
                        "flexWrap": "wrap",
                        "gap": "8px",
                        "maxWidth": "1200px",
                        "margin": "0 auto",
                    },
                )
            ],
            style={
                "fontSize": "12px",
                "color": "#AAAAAA",
                "padding": "12px 20px",
                "marginTop": "12px",
                "borderTop": "1px solid #333333",
                "width": "100%",
                "boxSizing": "border-box",
            },
        ),

        dcc.Store(id="timeseries-range-rfr"),
        dcc.Store(id="port-weights"),
        dcc.Store(id="ref-data"),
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
    Output("ref-data", "data"),
    Output("portfolio-components", "data"),
    Output("historical-portfolio-returns", "data"),
    Output("timeseries-start-id", "date"),
    Output("timeseries-end-id", "date"),
    Input("startup", "n_intervals"),
)
def setup_dashboard(_):
    debug_messages = []
    portfolio_return_json = None
    min_date = max_date = None
    basic_ref_data = {}

    try:

        with open("data/portfolio_components.json", "r") as sector_file:
            portfolio_components = json.load(sector_file)

        with open("data/hist_prices.json", "r") as hist_price_file:
            hist_prices = json.load(hist_price_file)

        historical_portfolio_returns, min_date, max_date = transform_utils.transform_hist_prices_to_returns(hist_prices)

        # Keep only the last 365 calendar days
        #min_date = max_date - pd.Timedelta(days=365)
        #historical_portfolio_returns = historical_portfolio_returns.loc[historical_portfolio_returns.index >= min_date]

        portfolio_return_json = transform_utils.returns_to_json(historical_portfolio_returns)

        for portfolio_component in portfolio_components:
            basic_ref_data[portfolio_component['symbol']] = portfolio_component['name']

    except Exception as e:
        debug_messages.append(f"Error: {str(e)}")

    return (
            basic_ref_data,
            portfolio_components,
            portfolio_return_json,
            min_date, max_date,
    )

@app.callback(
    Output("portfolio-returns", "data"),
    Input("historical-portfolio-returns", "data"),
    Input("timeseries-range-rfr", "data")
)
def display_returns(historical_portfolio_returns_json, timeseries_range_rfr):

    if not historical_portfolio_returns_json or not timeseries_range_rfr:
        raise dash.exceptions.PreventUpdate

    returns = transform_utils.json_to_returns(historical_portfolio_returns_json)

    start_date = pd.to_datetime(timeseries_range_rfr['start_date'])
    end_date = pd.to_datetime(timeseries_range_rfr['end_date'])

    returns = returns.loc[
        (returns.index >= start_date) &
        (returns.index <= end_date)
    ]
    portfolio_returns_json = transform_utils.returns_to_json(returns)

    return portfolio_returns_json

@app.callback(
    Output("port-weights", "data"),
    Output("port-alloc", "figure"),
    Output("frontier-chart", "figure"),
    Output("frontier-area-chart", "figure"),
    Output("risk-measures", "data"),
    Output("risk-measures-bar", "figure"),
    Input("portfolio-returns", "data"),
    Input("timeseries-range-rfr", "data"),
    Input("optimization-params-id", "data"),

    running=[
        (
                Output("optimization-loading", "style"),
                {
                    "display": "flex",
                    "alignItems": "center",
                    "color": "#00bc8c",
                    "fontSize": "14px",
                },
                {
                    "display": "none",
                    "color": "#00bc8c",
                    "fontSize": "14px",
                },
        )
    ],
)
def optimize_portfolio(historical_portfolio_returns_json, timeseries_range_rfr, optimization_params):

    if not historical_portfolio_returns_json or not timeseries_range_rfr or not optimization_params:
        raise dash.exceptions.PreventUpdate

    risk_free_rate = timeseries_range_rfr['risk_free_rate']

    returns = transform_utils.json_to_returns(historical_portfolio_returns_json)

    daily_rf = (1 + risk_free_rate/100.0) ** (1 / 252) - 1

    portfolio, weights = portfolio_optimization.get_portfolio_weights( model=optimization_params['model'],
                                                            risk_measure=optimization_params['rm'],
                                                            obj=optimization_params['obj'],
                                                            returns=returns, risk_free_rate=daily_rf, risk_aversion_factor=optimization_params['risk_aversion'])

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
    return (
            weights.to_dict().get('weights',{}),
            portfolio_optimization_snapshot['allocation-chart'],
            portfolio_optimization_snapshot['frontier-chart'],
            portfolio_optimization_snapshot['frontier-area-chart'],
            portfolio_risk_measures['risk-measures'],
            portfolio_risk_measures['risk-measures-chart'],
            )

@app.callback(
    Output("main-accordion", "active_item"),
    Input("port-weights", "data"),
    prevent_initial_call=True
)
def expand_accordion_after_optimization(weights):

    if not weights:
        raise dash.exceptions.PreventUpdate

    return [
        "returns",
        "portfolio-optimization",
        "portfolio-efficient-frontier",
        "portfolio-risk-measures"
    ]


# =============================
# Local Development
# =============================
if __name__ == "__main__":
    host = os.getenv("DASH_HOST", "127.0.0.1")
    port = int(os.getenv("DASH_PORT", "8050"))
    debug = os.getenv("DASH_DEBUG", "true").lower() == "true"

    app.run(host=host, port=port, debug=debug)