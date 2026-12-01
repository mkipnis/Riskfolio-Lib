# Copyright (c) Mike Kipnis - RiskFolio - Dashboard

import copy

import dash
import dash_ag_grid as dag
from dash import Input, Output, State
from dash import dcc, html
from dash import callback_context as ctx
import dash_bootstrap_components as dbc

from components.GraphPanel import GraphPanel
from reports.portfolio_optimization import RiskMeasures, ObjectiveFunctions, Models


class OptimizationParamPanel(object):

    def __init__(self, app: dash.Dash, optimization_params_id):
        self.app = app

        self.risk_measure_id = "risk-measure-dropdown"
        self.objective_id = "objective-dropdown"
        self.model_id = "model-dropdown"

        self.optimization_params_id = optimization_params_id

        self._register_callbacks()

    def layout(self):
        return html.Div(
            [
        dbc.Row(
            [
                dbc.Col(
                    dbc.Row(
                        [
                            # Controls on the left
                            dbc.Col(
                                [
                                    dbc.Row(
                                        [
                                            dbc.Col(
                                                html.Label(
                                                    "Risk Measure:",
                                                    className="form-row-label"
                                                ),
                                            ),
                                            dbc.Col(
                                                dcc.Dropdown(
                                                    id=self.risk_measure_id,
                                                    options=[
                                                        {
                                                            "label": f"{label} ({value})",
                                                            "value": value,
                                                        }
                                                        for value, label in RiskMeasures.items()
                                                    ],
                                                    value="MV",
                                                    clearable=False,
                                                    className="dark-dropdown",
                                                ),
                                            ),
                                        ],
                                        className="align-items-center mb-2",
                                    ),

                                    dbc.Row(
                                        [
                                            dbc.Col(
                                                html.Label(
                                                    "Objective Function:",
                                                    className="form-row-label"
                                                ),
                                            ),
                                            dbc.Col(
                                                dcc.Dropdown(
                                                    id=self.objective_id,
                                                    options=[
                                                        {"label": label, "value": value}
                                                        for value, label in ObjectiveFunctions.items()
                                                    ],
                                                    value="Sharpe",
                                                    clearable=False,
                                                    className="dark-dropdown",
                                                ),
                                            ),
                                        ],
                                        className="align-items-center mb-2",
                                    ),

                                    dbc.Row(
                                        [
                                            dbc.Col(
                                                html.Label(
                                                    "Model:",
                                                    className="form-row-label"
                                                ),
                                            ),
                                            dbc.Col(
                                                dcc.Dropdown(
                                                    id=self.model_id,
                                                    options=[
                                                        {"label": label, "value": value}
                                                        for value, label in Models.items()
                                                    ],
                                                    value="Classic",
                                                    clearable=False,
                                                    className="dark-dropdown",
                                                ),
                                            ),
                                        ],
                                        className="align-items-center mb-2",
                                        style={"display": "none"},
                                    ),
                                ],
                            ),
                        ],
                        className="align-items-start",
                    ),
                ),
            ],
        ),

            ]
        )


    def _register_callbacks(self):
        @self.app.callback(
            Output(self.optimization_params_id, "data"),
            Input(self.model_id, "value"),
            Input(self.risk_measure_id, "value"),
            Input(self.objective_id, "value"),
        )
        def on_data_ready(model, risk_measure, objective):
            if not model or not risk_measure or not objective:
                return {}

            return {'model':model, 'rm':risk_measure, 'obj':objective}
