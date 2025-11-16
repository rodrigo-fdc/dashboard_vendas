import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc
from dash_bootstrap_templates import load_figure_template

load_figure_template("minty")

import pandas as pd
import numpy as np

import plotly.express as px
import plotly.graph_objects as go


app = dash.Dash(external_stylesheets=[dbc.themes.MINTY])

server = app.server

df_data = pd.read_csv("supermarket_sales.csv")
df_data["Date"] = pd.to_datetime(df_data["Date"])


# =============Layout==============#
app.layout = html.Div(
    id="main-div",
    children=[
        dbc.Container(
            [
                dbc.Row(
                    [
                        dbc.Col(
                            dbc.Card(
                                [
                                    html.H2(
                                        "VENDAS",
                                        style={"textAlign": "center", "font-size": "50px"},
                                    ),
                                    html.H6(
                                        "Dashboard de analise de vendas de supermercado",
                                        style={"textAlign": "center"},
                                    ),
                                    html.Hr(),
                                    html.H6("Cidades"),
                                    dcc.Checklist(
                                        df_data["City"].value_counts().index,
                                        df_data["City"].value_counts().index,
                                        id="city-checklist",
                                        inputStyle={
                                            "margin-right": "5px",
                                            "margin-left": "20px",
                                        },
                                    ),
                                    html.Hr(),
                                    html.H6("Variáveis de Análise:"),
                                    dcc.RadioItems(
                                        ["gross income", "Rating"],
                                        "gross income",
                                        id="main-variable",
                                        inputStyle={
                                            "margin-right": "5px",
                                            "margin-left": "20px",
                                        },
                                    ),
                                ],
                                style={"margin": "20px", "padding": "10px"},
                            ),
                            sm=3,
                        ),
                        dbc.Col(
                            [
                                dbc.Row(
                                    [
                                        dbc.Col(
                                            dcc.Graph(id="city-figure"),
                                            sm=4,
                                        ),
                                        dbc.Col(
                                            dcc.Graph(id="gender-figure"),
                                            sm=4,
                                        ),
                                        dbc.Col(
                                            dcc.Graph(id="pay-figure"),
                                            sm=4,
                                        ),
                                    ]
                                ),
                                dbc.Row(
                                    [
                                        dcc.Graph(id="income_per_date-figure"),
                                    ]
                                ),
                                dbc.Row(
                                    [
                                        dcc.Graph(id="income_per_product-figure"),
                                    ]
                                ),
                            ],
                            sm=9,
                        ),
                    ],
                    align="start",
                )
            ],
            fluid=True,
        )
    ],
)


# ============Callbacks============#
@app.callback(
    [
        Output("city-figure", "figure"),
        Output("gender-figure", "figure"),
        Output("pay-figure", "figure"),
        Output("income_per_date-figure", "figure"),
        Output("income_per_product-figure", "figure"),
    ],
    [Input("city-checklist", "value"), Input("main-variable", "value")],
)
def render_graphs(cities, main_variable):
    operation = np.sum if main_variable == "gross income" else np.mean

    df_filtred = df_data[df_data["City"].isin(cities)]

    df_city = (
        df_filtred.groupby("City")[main_variable].apply(operation).to_frame().reset_index()
    )
    df_gender = (
        df_filtred.groupby(["Gender", "City"])[main_variable].apply(operation).to_frame().reset_index()
    )
    df_payment = (
        df_filtred.groupby("Payment")[main_variable].apply(operation).to_frame().reset_index()
    )
    df_date = (
        df_filtred.groupby("Date")[main_variable].apply(operation).to_frame().reset_index()
    )
    df_product_income = (
        df_filtred.groupby(["Product line", "City"])[main_variable]
        .apply(operation)
        .to_frame()
        .reset_index()
    )

    fig_city = px.bar(df_city, x="City")
    
    fig_gender = px.bar(
        df_gender,
        x="Gender",
        y=main_variable,
        color="City",
        barmode="group",
    )
    fig_payment = px.bar(
        df_payment,
        y="Payment",
        x=main_variable,
        orientation="h",
    )
    fig_income_date = px.line(
        df_date.sort_values("Date"),
        x="Date",
        y=main_variable,
    )
    fig_product_income = px.bar(
        df_product_income,
        y="Product line",
        x=main_variable,
        color="City",
        orientation="h",
        barmode="group",
    )
    
    fig_city.update_layout(margin=dict(l=0, r=0, t=20, b=20), height=200, template="minty")
    fig_gender.update_layout(margin=dict(l=0, r=0, t=20, b=20), height=200, template="minty")
    fig_payment.update_layout(margin=dict(l=0, r=0, t=20, b=20), height=200, template="minty")
    fig_income_date.update_layout(margin=dict(l=0, r=0, t=20, b=20), height=200, template="minty")
    fig_product_income.update_layout(margin=dict(l=0, r=0, t=20, b=20), height=300, template="minty")

    return fig_city, fig_gender, fig_payment, fig_income_date, fig_product_income


# ============Run Server===========#
if __name__ == "__main__":
    app.run(debug=True)
