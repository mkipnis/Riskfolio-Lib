# Copyright (c) Mike Kipnis - RiskFolio - Dashboard
import pandas as pd
import riskfolio as rp
from io import StringIO

def returns_to_json(Y):
    return Y.to_json(orient="split", date_format="iso")

def json_to_returns(json_data):
    Y = pd.read_json(StringIO(json_data), orient="split")
    # Restore datetime index
    Y.index = pd.to_datetime(Y.index)
    # Ensure numeric values
    return Y.astype(float)

def transform_hist_prices_to_returns(hist_prices):
    df = pd.DataFrame(hist_prices)
    df["close"] = pd.to_numeric(df["close"], errors="coerce")
    df["price_date"] = pd.to_datetime(df["price_date"].astype(str), format="%Y%m%d")
    prices = (df.pivot(index="price_date", columns="symbol", values="close").sort_index())
    min_date = prices.index.min()
    max_date = prices.index.max()
    return prices.pct_change().dropna(how="all"), min_date, max_date