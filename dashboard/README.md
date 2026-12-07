## Portfolio Optimization

This project provides an example of a Plotly/Dash-based dashboard that wraps and demonstrates the functionality of **Riskfolio-Lib** through an interactive web interface.

Currently, the dashboard implements portfolio optimization capabilities, allowing users to configure optimization parameters, select risk measures and objective functions, and visualize optimization results through interactive charts and reports.

The implemented functionality is inspired by the portfolio optimization example presented in the following article:

[Riskfolio-Lib: Portfolio Optimization with Python](https://medium.com/@orenji.eirl/riskfolio-lib-portfolio-optimization-with-python-650c6223e8b1)

The goal of this project is to provide a practical, interactive demonstration of Riskfolio-Lib's portfolio optimization capabilities while making its functionality more accessible through a user-friendly dashboard.

![RiskFolio Dashboard](media/portfolio_optimization.gif)

## Setup the environment

```
python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install pip-tools

pip install -r requirements.txt
```
## Run the portfolio optimization dashboard
```
python portfolio_optimization_dashboard.py
```
