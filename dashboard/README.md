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
pip install -r requirements.txt
```

## Run the Portfolio Optimization Dashboard

Start the Dash application:

```bash
python portfolio_optimization_dashboard.py
```

Once the application starts, open your web browser and navigate to:

[http://127.0.0.1:8050/](http://127.0.0.1:8050/)

The portfolio optimization dashboard will be available in your browser.

### Contact

Email: [mike.kipnis@gmail.com](mailto:mike.kipnis@gmail.com)
