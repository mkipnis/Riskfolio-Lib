
# Copyright (c) Mike Kipnis - RiskFolio - Dashboard

import dash
import dash_ag_grid as dag
import pandas as pd
from dash import Input, Output, html

import reports.portfolio_optimization as portfolio_optimization
import utils.transform_utils as transform_utils


class ReturnsPanel:

    def __init__(self, app: dash.Dash):
        self.app = app
        self.returns_grid = "returns-grid"

        self.grid = dag.AgGrid(
            id=self.returns_grid,
            columnDefs=[],
            rowData=[],
            dashGridOptions={
                "rowSelection": "single",
                "theme": "legacy"
            },
            defaultColDef={
                "flex": 1,
                "minWidth": 80,
                "resizable": True,
                "sortable": True,
                "filter": True,
            },
            style={"height": "40vh", "width": "100%"},
            className="ag-theme-balham-dark"
        )

        self._register_callbacks()

    def layout(self):
        return html.Div([self.grid])

    def _register_callbacks(self):

        @self.app.callback(
            Output(self.returns_grid, "columnDefs"),
            Output(self.returns_grid, "rowData"),
            Output("portfolio-returns-matrix", "data"),
            Input("portfolio-returns", "data"),
            prevent_initial_call=True
        )
        def on_data_ready(portfolio_returns_json):

            if not portfolio_returns_json:
                return [], [], {}

            portfolio_returns = transform_utils.json_to_returns(portfolio_returns_json)

            grid_df = portfolio_returns.reset_index()

            returns_json = portfolio_returns.to_json(
                orient="split",
                date_format="iso"
            )

            grid_df["index"] = (
                grid_df["index"].dt.strftime("%Y-%m-%d")
            )

            column_defs = []

            for col in grid_df.columns:

                col_def = {
                    "headerName": col,
                    "field": col,
                    "sortable": True,
                    "filter": True,
                    "resizable": True,
                }

                if col != "index":
                    col_def.update({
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
                        "filter": "agNumberColumnFilter",
                    })
                else:
                    col_def["headerName"] = "PriceDate"

                column_defs.append(col_def)

            rows = grid_df.to_dict("records")

            return column_defs, rows, returns_json
