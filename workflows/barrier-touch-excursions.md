# Barrier touches and excursions

## Objective

Report positive and negative level-touch probabilities and excursion quantiles by horizon. Touches refer to hourly closes; compare with hourly closes and separately with 15-minute highs/lows using the Python example.

## Agent prompt

> Start with `list_assets` if needed. Call `realized_scores(asset="Bitcoin")` and `latest_forecast(asset="Bitcoin", detail="full")` once. Use the returned fields: excursion.p_touch; mfe_q; mae_q. Report positive and negative level-touch probabilities and excursion quantiles by horizon. Touches refer to hourly closes; compare with hourly closes and separately with 15-minute highs/lows using the Python example. Report asset, as_of, horizon, units and available sample counts. If required fields are absent, identify them and use the linked REST example for historical verification. Do not invent observations or run additional charged retrieval without an explicit budget.

## Market data verification

Use `market_data` to retrieve actual bars for the same asset and time window. Match hourly close `t` to `as_of + horizon` and use only resolved outcomes. For intrabar excursion comparisons, request 15-minute bars separately. Market data consumes no forecast credits.

## Forecast credits

Initial MCP analysis: 1 forecast credit. The separate Python evaluation retrieves historical forecasts through REST and charges per forecast delivered. Market data is free.

## Runnable verification

[View Python implementation](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/04_barrier_touch_excursions.py)

Clone the [forecast-examples repository](https://github.com/Nautilus-Seneca/forecast-examples), install its requirements, configure `SENECA_API_KEY`, and inspect the command options:

```bash
python examples/04_barrier_touch_excursions.py --help
```

See the [verification guide](../docs/forecast-verification.md) for timing, units and credit accounting.

[Tool reference](../docs/forecast-tools.md) · [All workflows](README.md)
