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
