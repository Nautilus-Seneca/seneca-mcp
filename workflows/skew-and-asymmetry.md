# Skew and asymmetry

## Objective

Compare skew, mean versus median and conditional up/down move magnitudes. Report ratios only where denominators are nonzero; use historical groups to examine realized asymmetry.

## Agent prompt

> Start with `list_assets` if needed. Call `realized_scores(asset="Bitcoin")` and `latest_forecast(asset="Bitcoin", detail="full")` once. Use the returned fields: ret.skew; ret.mean; ret.median; dir.e_move_up; dir.e_move_down. Compare skew, mean versus median and conditional up/down move magnitudes. Report ratios only where denominators are nonzero; use historical groups to examine realized asymmetry. Report asset, as_of, horizon, units and available sample counts. If required fields are absent, identify them and use the linked REST example for historical verification. Do not invent observations or run additional charged retrieval without an explicit budget.

## Market data verification

Use `market_data` to retrieve actual bars for the same asset and time window. Match hourly close `t` to `as_of + horizon` and use only resolved outcomes. For intrabar excursion comparisons, request 15-minute bars separately. Market data consumes no forecast credits.

## Forecast credits

Initial MCP analysis: 1 forecast credit. The separate Python evaluation retrieves historical forecasts through REST and charges per forecast delivered. Market data is free.

## Runnable verification

[View Python implementation](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/06_skew_and_asymmetry.py)

Clone the [forecast-examples repository](https://github.com/Nautilus-Seneca/forecast-examples), install its requirements, configure `SENECA_API_KEY`, and inspect the command options:

```bash
python examples/06_skew_and_asymmetry.py --help
```

See the [verification guide](../docs/forecast-verification.md) for timing, units and credit accounting.

[Tool reference](../docs/forecast-tools.md) · [All workflows](README.md)
