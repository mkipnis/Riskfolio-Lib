# Copyright (c) Mike Kipnis - RiskFolio - Dashboard

import dash
from dash import Input, Output
from dash import dcc, html
import dash_bootstrap_components as dbc

from components.Constants import RiskMeasures, ObjectiveFunctions, Models


class OptimizationParamPanel(object):

    def __init__(self, app: dash.Dash, optimization_params_id):
        self.app = app

        self.risk_measure_id = "risk-measure-dropdown"
        self.objective_id = "objective-dropdown"
        self.model_id = "model-dropdown"
        self.risk_aversion_factor = "risk-aversion-factor"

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

                                    dbc.Row(
                                        [
                                            dbc.Col(
                                                html.Label(
                                                    "Risk Aversion Factor:",
                                                    className="form-row-label"
                                                ),
                                            ),
                                            dbc.Col(
                                                dbc.Input(
                                                    id=self.risk_aversion_factor,
                                                    type="number",
                                                    value=0,
                                                    step=0.25,
                                                    min=0,
                                                    debounce=True,
                                                    className="text-style",
                                                    style={"width": "90px"},
                                                )
                                            ),
                                        ],
                                        className="align-items-center mb-2",
                                        id="risk-aversion-factor-container",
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
            Output("risk-aversion-factor-container", "style"),
            Input(self.objective_id, "value"),
        )
        def toggle_risk_aversion(objective):

            if objective == "Utility":
                return {
                    "display": "flex",
                }

            return {
                "display": "none",
            }

        @self.app.callback(
            Output(self.optimization_params_id, "data"),
            Input(self.model_id, "value"),
            Input(self.risk_measure_id, "value"),
            Input(self.objective_id, "value"),
            Input(self.risk_aversion_factor, "value"),
        )
        def on_data_ready(model, risk_measure, objective, risk_aversion):
            if not model or not risk_measure or not objective:
                return {}

            return {'model':model, 'rm':risk_measure, 'obj':objective,  "risk_aversion": risk_aversion}
