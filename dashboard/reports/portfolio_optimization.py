from io import StringIO

import pandas as pd
import riskfolio as rp

from charts.pie_chart import plot_pie
from charts.plot_frontier import plot_frontier
from charts.frontier_area import plot_frontier_area

import plotly.express as px

# 'MV': Standard Deviation.
# 'MAD': Mean Absolute Deviation.
# 'MSV': Semi Standard Deviation.
# 'FLPM': First Lower Partial Moment (Omega Ratio).
# 'SLPM': Second Lower Partial Moment (Sortino Ratio).
# 'CVaR': Conditional Value at Risk.
# 'EVaR': Entropic Value at Risk.
# 'WR': Worst Realization (Minimax)
# 'MDD': Maximum Drawdown of uncompounded cumulative returns (Calmar Ratio).
# 'ADD': Average Drawdown of uncompounded cumulative returns.
# 'CDaR': Conditional Drawdown at Risk of uncompounded cumulative returns.
# 'EDaR': Entropic Drawdown at Risk of uncompounded cumulative returns.
# 'UCI': Ulcer Index of uncompounded cumulative returns.

RiskMeasures = {
    'MV': 'Standard Deviation',
    'MAD': 'Mean Absolute Deviation',
    'MSV': 'Semi Standard Deviation',
    'FLPM': 'First Lower Partial Moment (Omega Ratio)',
    'SLPM': 'Second Lower Partial Moment (Sortino Ratio)',
    'CVaR': 'Conditional Value at Risk',
    'EVaR': 'Entropic Value at Risk',
    'WR': 'Worst Realization (Minimax)',
    'MDD': 'Maximum Drawdown of uncompounded cumulative returns (Calmar Ratio)',
    'ADD': 'Average Drawdown of uncompounded cumulative returns',
    'CDaR': 'Conditional Drawdown at Risk of uncompounded cumulative returns',
    'EDaR': 'Entropic Drawdown at Risk of uncompounded cumulative returns',
    'UCI': 'Ulcer Index of uncompounded cumulative returns'
}

# Objective function, could be MinRisk, MaxRet, Utility or Sharpe
ObjectiveFunctions = {
    'Sharpe':'Sharpe',
    'MinRisk':'MinRisk',
    'MaxRet': 'MaxRet',
    'Utility': 'Utility'
}

# Models - Classic(historical), BL(Black Litterman), FM(Factor Model) or BL_FM(Black litterman with factors)
Models = {
    'Classic':' Classic(historical)',
    'BL': 'BL(Black Litterman)',
    'FM': 'FM(Factor Model',
    'BL_FM': 'BL_FM(Black litterman with factors)'
}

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

def get_portfolio_weights(model, risk_measure, obj, returns, risk_free_rate = 0):
    # Building the portfolio object
    port = rp.Portfolio(returns=returns)
    # Select method and estimate input parameters:
    # Method to estimate expected returns based on historical data
    method_mu = 'hist'
    # Method to estimate covariance matrix based on historical data
    method_cov = 'hist'
    # Estimate mean and covariance based on historical data
    port.assets_stats(method_mu=method_mu, method_cov=method_cov)

    # Estimate optimal portfolio:
    #model = 'Classic'  # Could be Classic(historical), BL(Black Litterman), FM(Factor Model) or BL_FM(Black litterman with factors)
    #rm = 'MV'  # Risk measure used, there are 13 available risk measures
    #obj = 'Sharpe'  # Objective function, could be MinRisk, MaxRet, Utility or Sharpe
    hist = True  # Use historical scenarios for risk measures that depend on scenarios
    #rf = 0  # Risk free rate
    l = 0  # Risk aversion factor, only useful when obj is 'Utility'
    return port, port.optimization(model=model, rm=risk_measure, obj=obj, rf=risk_free_rate, l=l, hist=hist)

def create_portfolio_optimization_snapshot(port, weights, model, risk_measure, risk_free_rate):

    allocation_chart = plot_pie(weights, title = "Sharpe Mean Variance",)

    points = 50  # Number of points of the frontier
    frontier = port.efficient_frontier(model=model,
                                       rm=risk_measure,
                                       points=points,
                                       rf=risk_free_rate,
                                       hist=True)

    label = 'Max Risk Adjusted Return Portfolio'  # Title of plot
    mu = port.mu  # Expected returns
    cov = port.cov  # Covariance matrix
    returns = port.returns  # Returns of the assets

    frontier_chart = plot_frontier(w_frontier=frontier,
                                   mu=mu,
                                   cov=cov,
                                   returns=returns,
                                   rm=risk_measure,
                                   rf=risk_free_rate,
                                   alpha=0.05,
                                   cmap='viridis',
                                   w=weights,
                                   label=label)

    frontier_area = plot_frontier_area(
                    w_frontier=frontier,
                    cmap="Set3", height=500, width=700
    )

    return {
            'allocation-chart': allocation_chart,
            'frontier-chart':frontier_chart,
            'frontier-area-chart':frontier_area,
        }


def get_risk_measures(port, model, obj, risk_free_rate):
    # Risk Measures available:
    #
    # 'MV': Standard Deviation.
    # 'MAD': Mean Absolute Deviation.
    # 'MSV': Semi Standard Deviation.
    # 'FLPM': First Lower Partial Moment (Omega Ratio).
    # 'SLPM': Second Lower Partial Moment (Sortino Ratio).
    # 'CVaR': Conditional Value at Risk.
    # 'EVaR': Entropic Value at Risk.
    # 'WR': Worst Realization (Minimax)
    # 'MDD': Maximum Drawdown of uncompounded cumulative returns (Calmar Ratio).
    # 'ADD': Average Drawdown of uncompounded cumulative returns.
    # 'CDaR': Conditional Drawdown at Risk of uncompounded cumulative returns.
    # 'EDaR': Entropic Drawdown at Risk of uncompounded cumulative returns.
    # 'UCI': Ulcer Index of uncompounded cumulative returns.
    rms = [
        'MV', 'MAD', 'MSV', 'FLPM', 'SLPM', 'CVaR',
        'EVaR', 'WR', 'MDD', 'ADD', 'CDaR', 'UCI', 'EDaR'
    ]

    w_s = pd.DataFrame()

    for i in rms:
        w = port.optimization(
            model=model,
            rm=i,
            obj=obj,
            rf=risk_free_rate,
            l=0,
            hist=True
        )

        if w is not None:
            w.columns = [i]
            w_s = pd.concat([w_s, w], axis=1)

    # Plotting a comparison of asset weights for each portfolio
    risk_measures_chart = px.bar(
        w_s,
        barmode="group",
        title="Comparison of Asset Weights Across Portfolios",
        labels={
            "index": "Asset",
            "value": "Weight",
            "variable": "Portfolio",
        },
    )

    risk_measures_chart.update_layout(
        width=1400,
        height=600,
        xaxis_title="Asset",
        yaxis_title="Weight",
        legend_title="Portfolio",
        margin=dict(l=40, r=40, t=60, b=40),
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )

    return {
            'risk-measures-chart': risk_measures_chart,
            'risk-measures': w_s.reset_index().to_dict("records")
        }