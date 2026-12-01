
# Copyright (c) Mike Kipnis - RiskFolio - Dashboard

import dash
from dash import dcc, html, Input, Output
import dash_bootstrap_components as dbc


class ControlPanel:

    def __init__(self, app: dash.Dash):
        self.app = app

    def layout(self):
        return html.Div(
            [
                dbc.Row(
                    [
                        dbc.Col(
                            dbc.Row(
                                [
                                    dbc.Col(
                                        html.Label("From:", className="form-row-label"),
                                        width="auto",
                                    ),
                                    dbc.Col(
                                        dcc.DatePickerSingle(
                                            id="timeseries-start-id",
                                            className="datepicker-narrow",
                                        ),
                                        width="auto",
                                    ),
                                ],
                                className="g-2 align-items-center flex-nowrap",
                            ),
                            width="auto",
                        ),
                        dbc.Col(
                            dbc.Row(
                                [
                                    dbc.Col(
                                        html.Label("To:", className="form-row-label"),
                                        width="auto",
                                    ),
                                    dbc.Col(
                                        dcc.DatePickerSingle(
                                            id="timeseries-end-id",
                                            className="datepicker-narrow",
                                        ),
                                        width="auto",
                                    ),
                                ],
                                className="g-2 align-items-center flex-nowrap",
                            ),
                            width="auto",
                        ),
                        dbc.Col(
                            dbc.Row(
                                [
                                    dbc.Col(
                                        html.Label(
                                            "Risk-Free Rate (%):",
                                            className="form-row-label",
                                            style={"whiteSpace": "nowrap"},
                                        ),
                                        width="auto",
                                    ),
                                    dbc.Col(
                                        dbc.Input(
                                            id="risk-free-rate",
                                            type="number",
                                            value=5.75,
                                            step=0.25,
                                            min=0,
                                            className="text-style",
                                            style={"width": "90px"},
                                        ),
                                        width="auto",
                                    ),
                                ],
                                className="g-2 align-items-center flex-nowrap",
                            ),
                            width="auto",
                        ),
                    ],
                    className="g-3 align-items-center flex-nowrap mb-3",
                ),
            ]
        )