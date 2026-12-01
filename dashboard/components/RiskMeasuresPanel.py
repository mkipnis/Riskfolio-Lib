
# Copyright (c) Mike Kipnis - RiskFolio - Dashboard

import dash
import dash_ag_grid as dag
import pandas as pd
from dash import Input, Output, html


class RiskMeasuresPanel:

    def __init__(self, app: dash.Dash):
        self.app = app
        self.risk_measures_grid = "risk-measures-grid"

        self.grid = dag.AgGrid(
            id=self.risk_measures_grid,
            columnDefs=[],
            rowData=[],
            dashGridOptions={
                "rowSelection": "single",
                "theme": "legacy",
                "animateRows": True,
                "suppressMovableColumns": False,
            },
            defaultColDef={
                "flex": 1,
                "minWidth": 80,
                "resizable": True,
                "sortable": True,
                "filter": True,
            },
            style={"height": "80vh", "width": "100%"},
            className="ag-theme-balham-dark"
        )

        self._register_callbacks()

    def layout(self):
        return html.Div([self.grid])

    def _register_callbacks(self):

        @self.app.callback(
            Output(self.risk_measures_grid, "columnDefs"),
            Output(self.risk_measures_grid, "rowData"),
            Input("risk-measures", "data"),
            prevent_initial_call=True
        )
        def on_data_ready(risk_measures):

            if not risk_measures:
                return [], []

            df = pd.DataFrame(risk_measures)

            asset_column = "Asset" if "Asset" in df.columns else "index"

            column_defs = [
                {
                    "field": asset_column,
                    "headerName": "Asset",
                    "pinned": "left",
                    "sortable": True,
                    "filter": True,
                    "minWidth": 120,
                }
            ]

            for col in df.columns:

                if col == asset_column:
                    continue

                column_defs.append({
                    "field": col,
                    "headerName": col,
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
                })

            rows = df.to_dict("records")

            return column_defs, rows
