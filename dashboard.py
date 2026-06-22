import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc

# Load Data
df = pd.read_csv(
    "data/Sample - Superstore.csv",
    encoding="latin1"
)

# KPI Values
total_sales = round(df["Sales"].sum(), 2)
total_profit = round(df["Profit"].sum(), 2)
total_orders = df["Order ID"].nunique()

# Charts
sales_region = px.bar(
    df.groupby("Region")["Sales"].sum().reset_index(),
    x="Region",
    y="Sales",
    title="Sales by Region"
)

profit_category = px.bar(
    df.groupby("Category")["Profit"].sum().reset_index(),
    x="Category",
    y="Profit",
    title="Profit by Category"
)

segment_chart = px.pie(
    df,
    names="Segment",
    values="Sales",
    title="Sales by Segment"
)

# Dash App
app = Dash(__name__)

app.layout = html.Div([

    html.H1(
        "Sales Forecasting Dashboard",
        style={"textAlign": "center"}
    ),

    html.Div([
        html.H2(f"Total Sales: ${total_sales:,.0f}"),
        html.H2(f"Total Profit: ${total_profit:,.0f}"),
        html.H2(f"Total Orders: {total_orders}")
    ]),

    dcc.Graph(figure=sales_region),
    dcc.Graph(figure=profit_category),
    dcc.Graph(figure=segment_chart)

])

if __name__ == "__main__":
    app.run(debug=True)