# Forecast analysis

Retrieve and interpret a full forecast across all four horizons.

## Agent prompt

> Call list_assets, realized_scores(asset="Bitcoin"), then latest_forecast(asset="Bitcoin", detail="full") once. Report as_of, the 1–4 hour horizons, direction and probability, mean and median return, 50/80/90% intervals, price quantiles, touch probabilities, turn probabilities and ensemble disagreement. Compare recent coverage against nominal intervals. Distinguish raw log-return fractions from summary percentage fields. Present one row per horizon and do not reduce the distribution to a single target.

## Forecast-credit budget

1 forecast credit. Actual charges depend on forecasts delivered.

## Expected output

A four-horizon table, uncertainty commentary and recent calibration context.

[Tool reference](../docs/forecast-tools.md) · [All workflows](README.md)
