# Derivatives Portfolio Risk Report

Personal project on **simulated data**. No real market or client positions.

## Portfolio

| Contract | Position | Contract size |
|---|---|---|
| Equity index | Long 4 | 50 |
| Crude | Short 3 | 1,000 |
| Gold | Long 2 | 100 |

## VaR backtest (499 days)

![Daily PnL and VaR](var_chart.png)

| Method | Latest 1-day 99% VaR | Breaches | Expected |
|---|---|---|---|
| Historical | 26,489 | 7 | about 5 |
| Parametric (normal) | 22,473 | 4 | about 5 |

## Stress test

| Scenario (equity / crude / gold) | PnL impact |
|---|---|
| Equity crash (-10% / -8% / +3%) | -62,094 |
| Oil spike (-3% / +15% / +2%) | -36,469 |
| All down (-7% / -12% / -5%) | -57,991 |

## Reading the results

- Both breach counts are close to the expected number. This sample is too small to say that either method is better.
- All three stress losses exceed the latest historical VaR (about 1.4 to 2.3 times), so VaR alone understates what an extreme day could cost.
- Suggested monitoring: set limits on both VaR and stress loss, and review each breach.

## Limitations

Positions are fixed, there are no options or margin calls, and Expected Shortfall is not yet calculated.
