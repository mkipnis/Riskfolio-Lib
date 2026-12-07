import dash
from dash import html, dcc
import plotly.graph_objects as go

class GraphPanel(html.Div):

    def __init__(self, app: dash.Dash, graph_id:str, title:str=None, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.graph_id = graph_id
        self.title = title

    def layout(self):
        return html.Div(
            [
                html.H2(self.title),

                html.Div(
                    [
                        dcc.Graph(
                            id=self.graph_id,
                            figure=go.Figure(),
                            config={"displayModeBar": False},
                            style={
                                "flex": "1",
                                "height": "500px",
                            }
                        )
                    ],
                    style={
                        "display": "flex",
                        "flexDirection": "row",
                        "gap": "10px",
                        "width": "100%",
                        "alignItems": "stretch"
                    }
                )
            ]
        )