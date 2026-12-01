# Copyright (c) Mike Kipnis - RiskFolio - Dashboard

import copy

import dash
import dash_ag_grid as dag
from dash import Input, Output, State
from dash import dcc, html
from dash import callback_context as ctx
import dash_bootstrap_components as dbc

from components.GraphPanel import GraphPanel
from components.OptimizationParamPanel import OptimizationParamPanel
from reports.portfolio_optimization import RiskMeasures, ObjectiveFunctions, Models


class WeightsPanel(object):

    def __init__(self, app: dash.Dash):
        self.app = app

        self.weights_grid = "weights-grid"

        self.grid = dag.AgGrid(
            id=self.weights_grid ,
            columnDefs=[
                {
                    "headerName": "Symbol",
                    "field": "symbol",
                    "cellStyle": {"textAlign": "left"},
                },
                {
                    "headerName": "Name",
                    "field": "name",
                    "cellClass": "text-left",
                },
                {
                    "headerName": "Weight",
                    "field": "weight",
                    "type": "numericColumn",
                    "valueFormatter": {
                        "function": (
                            "params.value == null ? '' : "
                            "d3.format('.2%')(params.value)"
                        )
                    },
                    "cellStyle": {
                        "function": "heatmapStyle(params)"
                    },
                    "sortable": True,
                    "filter": "agNumberColumnFilter",
                }

            ],
            rowData=[],
            dashGridOptions={
                "rowSelection": "single",
                "theme": "legacy"
            },

            # 🟦 GLOBAL cellStyle applied to all cells
            defaultColDef={
                "flex": 1,
                "minWidth": 80,
                "resizable": False,
            },

            # ✅ style must be a dict, not a string
            style={"height": "80vh", "width": "100%"},

            className="ag-theme-balham-dark"

        )

        self._register_callbacks()

    def layout(self):
        return html.Div(
            [
                dbc.Row(
                    [
                        # Grid on the right
                        dbc.Col(
                            self.grid,
                        ),
                    ],
                className="g-2",
            ),

            ]
        )

    def _register_callbacks(self):
        @self.app.callback(
            Output(self.weights_grid, "rowData"),
            Input("port-weights", "data"),
            prevent_initial_call=True
        )
        def on_data_ready(port_weights):
            if not port_weights:
                return []

            weights_rows = []

            for symbol, weight in port_weights.items():
                weights_rows.append({
                    'symbol': symbol,
                    'weight': weight
                })

            print(port_weights)

            return weights_rows