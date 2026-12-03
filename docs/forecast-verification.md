# Forecast verification with REST and MCP

Use the six MCP tools for forecast retrieval, recent realized scores and actual market data. Call `market_data` to retrieve hourly closes or 15-minute bars directly from an agent. For deeper historical evaluation use the companion [forecast-examples repository](https://github.com/Nautilus-Seneca/forecast-examples).

## REST interfaces

Base URL: `https://api.nautilus.finance/api/v1`. Authenticate with the `x-api-key` header.

| Endpoint | Purpose |
|---|---|
| `GET /forecasts` | Forecast history, up to 500 per request; newest first; `before` for paging using `prediction_datetime` (exclusive); `scores=1` for realized scores |
| `GET /public/market-data/{asset}` | Actual bars; `interval=1h` up to 90 days or `interval=15m` up to 30 days |
| `GET /public/market-data` | Available market data fields |
| `GET /credits` | Credit balance |

Market data is free and the documented rate limit is 60 requests per minute per key. The MCP `market_data` tool also provides actual bars at no forecast-credit cost. Discover its input schema before calling it.

## Align outcomes

- `as_of` is the conditioning hourly close in UTC; horizon k ends at `as_of + k hours`.
- Match that target to the actual bar close timestamp `t`. Exclude unresolved horizons.
- Realized cumulative log-return is `log(actual_close / forecast_close)`.
- Raw return fields are fractions; summary `_pct` fields are percent units.
- Hourly close touches differ from intrabar touches.

## Run the companion examples

```bash
git clone https://github.com/Nautilus-Seneca/forecast-examples.git
cd forecast-examples
pip install -r requirements.txt
python examples/01_binary_direction.py --help
```

Set `SENECA_API_KEY` in your environment before running authenticated queries. Forecast retrieval uses shared Seneca credits across REST and MCP. The companion REST helper requests only the remaining number of forecasts on each page, using an exclusive `prediction_datetime` cursor. Under the documented pagination behavior, `--num` bounds forecast credits for one retrieval; repeated runs and retries may incur additional charges.

Record asset, timestamp window, horizon, sample counts, baseline and evaluation method. The quantile example uses an in-window reference distribution, not an out-of-sample trading benchmark.

[Agent workflows](../workflows/README.md) · [Shared Python client](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/seneca.py)
