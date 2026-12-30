"""Personal project, SIMULATED data: daily PnL, VaR, backtest and stress test for a futures portfolio."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
names = ["EquityIndex", "Crude", "Gold"]
price0 = np.array([5000.0, 75.0, 2400.0])
multiplier = np.array([50, 1000, 100])      # contract size
position = np.array([4, -3, 2])             # + long, - short
vol = np.array([0.011, 0.022, 0.009])       # daily volatility assumption
corr = np.array([[1, .3, .1], [.3, 1, .2], [.1, .2, 1]])

# fat-tailed correlated returns, 750 trading days
z = rng.standard_normal((750, 3)) @ np.linalg.cholesky(corr).T
t = np.sqrt(3 / rng.chisquare(5, (750, 1)))  # Student-t(5), unit variance
returns = pd.DataFrame(z * t * vol, columns=names)
prices = price0 * (1 + returns).cumprod()

# daily PnL = position x multiplier x price change
pnl = (prices.diff() * position * multiplier).dropna().sum(axis=1)

# 1-day 99% VaR from the previous 250 days only (no look-ahead)
hist_var = -pnl.rolling(250).quantile(0.01).shift(1)
param_var = 2.326 * pnl.rolling(250).std().shift(1)

print("Latest PnL:", round(pnl.iloc[-1]))
for label, var in [("Historical", hist_var), ("Parametric", param_var)]:
    valid = var.notna()
    breaches = int((pnl[valid] < -var[valid]).sum())
    print(f"{label} VaR 99%: {var.iloc[-1]:,.0f} | breaches {breaches}/{valid.sum()} (expected {valid.sum()*0.01:.0f})")

exposure = position * multiplier * prices.iloc[-1].values
scenarios = {"Equity crash": [-.10, -.08, .03], "Oil spike": [-.03, .15, .02], "All down": [-.07, -.12, -.05]}
for name, shock in scenarios.items():
    print(f"Stress - {name}: {np.dot(exposure, shock):,.0f}")
