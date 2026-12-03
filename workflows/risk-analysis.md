# Risk analysis

Research downside distribution and potential market excursions.

## Agent prompt

> Call realized_scores(asset="Bitcoin") and latest_forecast(asset="Bitcoin", detail="full") once. For each horizon, report downside return quantiles, lower interval bounds, relevant negative level-touch probabilities and ensemble disagreement. Distinguish endpoint quantiles from path-touch probabilities. Identify stress scenarios and explain what position size, exposures and dependence inputs a downstream portfolio risk model would need. Do not estimate exact CVaR from a few quantiles or assume access to raw simulation paths.

## Forecast-credit budget

1 forecast credit. Actual charges depend on forecasts delivered.

## Expected output

Horizon-specific downside table, excursion risks and downstream risk inputs.

[Tool reference](../docs/forecast-tools.md) · [All workflows](README.md)
