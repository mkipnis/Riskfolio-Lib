# Copyright (c) Mike Kipnis - RiskFolio - Dashboard

import dash
import dash_ag_grid as dag
from dash import Input, Output, State
from dash import dcc, html
import dash_bootstrap_components as dbc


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
                    "width": 85,
                    "minWidth": 65,
                    "maxWidth": 105,
                    "cellStyle": {"textAlign": "left"},
                    "flex": 0,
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
            style={"height": "40vh", "width": "100%"},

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
            Input("ref-data", "data"),
            Input("port-weights", "data"),
            prevent_initial_call=True
        )
        def on_data_ready(ref_data, port_weights):
            if not ref_data or not port_weights:
                return []

            weights_rows = []

            for symbol, weight in port_weights.items():
                weights_rows.append({
                    'symbol': symbol,
                    'name': ref_data.get(symbol, ''),
                    'weight': weight
                })

            return weights_rows