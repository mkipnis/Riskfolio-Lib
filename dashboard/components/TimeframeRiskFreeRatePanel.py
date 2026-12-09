
# Copyright (c) Mike Kipnis - RiskFolio - Dashboard

import dash
from dash import dcc, html, Input, Output, no_update
import dash_bootstrap_components as dbc


class TimeframeRiskFreeRatePanel:

    def __init__(self, app: dash.Dash):
        self.app = app
        self._register_callback()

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
                                            debounce=True,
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

    def _register_callback(self):

        @self.app.callback(
            Output("timeseries-range-rfr", "data"),
            Input("timeseries-start-id", "date"),
            Input("timeseries-end-id", "date"),
            Input("risk-free-rate", "value"),
        )
        def on_data_ready(timeseries_start, timeseries_end, risk_free_rate):

            if not timeseries_start or not timeseries_end or risk_free_rate is None:
                return no_update

            return {
                "start_date": timeseries_start,
                "end_date": timeseries_end,
                "risk_free_rate": float(risk_free_rate)
            }
