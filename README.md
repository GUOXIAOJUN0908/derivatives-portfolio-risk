# Derivatives Portfolio Risk (personal project, simulated data)

A small Python exercise on market risk for a futures portfolio (equity index, crude, gold).

- Daily PnL from positions and contract multipliers
- 1-day 99% Value at Risk: historical and parametric, using a rolling 250-day window
- Backtest: counts days when the loss exceeded VaR
- Three stress scenarios

All prices are randomly generated (fat-tailed, correlated returns, fixed seed). No real market or client data.

## Run

    pip install numpy pandas
    python derivatives_var_project.py

## Results (seed 42)

| Method | Latest VaR | Breaches / days (expected about 5) |
|---|---|---|
| Historical | 26,489 | 7 / 499 |
| Parametric | 22,473 | 4 / 499 |

## Limitations

Simulated data, static positions, no margin or options, and VaR says nothing about the size of losses beyond the threshold (see Expected Shortfall).
