# Prediction market event probabilities

## Objective

For a specified positive USD strike at the one-hour horizon, compute log(strike/close), interpolate the 21-point return quantile grid to estimate the CDF, and report 1-CDF as the forecast-implied probability of finishing above strike. Compare settlement time and reference price before comparing event probabilities. No order placement.

## Agent prompt

> Start with `list_assets` if needed. Call `realized_scores(asset="Bitcoin")` and `latest_forecast(asset="Bitcoin", detail="full")` once. Use the returned fields: metrics.horizons["1"].ret.grid; close. For a specified positive USD strike at the one-hour horizon, compute log(strike/close), interpolate the 21-point return quantile grid to estimate the CDF, and report 1-CDF as the forecast-implied probability of finishing above strike. Compare settlement time and reference price before comparing event probabilities. No order placement. Report asset, as_of, horizon, units and available sample counts. If required fields are absent, identify them and use the linked REST example for historical verification. Do not invent observations or run additional charged retrieval without an explicit budget.

## Market data verification

Use `market_data` to retrieve actual bars for the same asset and time window. Match hourly close `t` to `as_of + horizon` and use only resolved outcomes. For intrabar excursion comparisons, request 15-minute bars separately. Market data consumes no forecast credits.

## Forecast credits

Initial MCP analysis: 1 forecast credit. The separate Python evaluation retrieves historical forecasts through REST and charges per forecast delivered. Market data is free.

## Runnable verification

[View Python implementation](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/08_prediction_markets.py)

Clone the [forecast-examples repository](https://github.com/Nautilus-Seneca/forecast-examples), install its requirements, configure `SENECA_API_KEY`, and inspect the command options:

```bash
python examples/08_prediction_markets.py --help
```

See the [verification guide](../docs/forecast-verification.md) for timing, units and credit accounting.

[Tool reference](../docs/forecast-tools.md) · [All workflows](README.md)
