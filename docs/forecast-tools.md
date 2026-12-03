# Seneca forecast tools

The hosted server reports its name as `Seneca Forecasts`. It serves Bitcoin, Ethereum and Solana on hourly (`1h`) bars, with horizons 1, 2, 3 and 4 hours. New forecasts normally appear within about two minutes of bar close. Asset aliases such as `btc`, `BTC` and `Bitcoin` resolve to the same asset.

## Tool reference


| Tool | Arguments | Returns | Charged |
|---|---|---|---|
| `list_assets` | — | assets, bars (`1h`), horizons `[1,2,3,4]`, units, glossary, billing note | no |
| `latest_forecast` | `asset`, `bar='1h'`, `detail='summary'` or `'full'` | newest forecast. `summary`: direction, P(direction), confidence, expected move % and price, typical move, 80 % range, turn probabilities, per-horizon rows, headline sentence. `full`: the whole document — per horizon `ret` (mean, median, sd, skew, kurtosis, quantiles 5–95, 50/80/90 % intervals), `price` quantiles, `dir` (P(up), sigma, expected up/down move, P(|move| > 1σ, 2σ)), `excursion` (touch probabilities ±0.25 % to ±2 %, expected range), ensemble disagreement; the `turn` block (P(top/bottom within 1–2 bars) at two reversal sizes) | 1 forecast |
| `forecast_at` | `asset`, `prediction_datetime` (ISO, the bar label), `bar`, `detail='full'` | the forecast published on that bar | 1 forecast |
| `forecast_history` | `asset`, `num=24` (max 168), `bar`, `before=None` (ISO, for paging) | compact rows, newest first | 1 per row |
| `realized_scores` | `asset`, `bar`, `recent_rows=24` (max 200) | one week of scored horizons: per horizon the share of outcomes inside the 50 / 80 / 90 % bands, mean PIT rank (0.5 = centred), mean CRPS; plus the newest scored rows (`realized`, `in_50/80/90`, `pit_rank`, `crps`) | no |
| `market_data` | `asset`, `fields`, `hours`, `interval` | Actual hourly or 15-minute market bars for forecast verification | no |

Asset names are forgiving: `btc`, `Bitcoin`, `BTC` all resolve. Unknown asset → tool error naming the three assets.


## Units and time

- Raw returns are cumulative log-returns expressed as fractions (0.01 corresponds approximately to 1%). Summary fields ending in `_pct` are expressed in percentage units.
- Prices are USD. Timestamps are ISO 8601 UTC.
- `prediction_datetime` identifies the bar on which a forecast was made. `as_of` identifies its close, the conditioning instant.
- Horizons are measured from that close; use matching horizons when comparing forecasts and realized outcomes.

## Example tool arguments

| Tool | JSON arguments | Credits |
|---|---|---:|
| `list_assets` | `{}` | 0 |
| `latest_forecast` | `{"asset":"Bitcoin","detail":"full"}` | 1 |
| `forecast_at` | `{"asset":"Bitcoin","prediction_datetime":"2026-11-12T14:00:00Z"}` | 1 |
| `forecast_history` | `{"asset":"Solana","num":12}` | Up to 12 |
| `realized_scores` | `{"asset":"Ethereum","recent_rows":24}` | 0 |
| `market_data` | `{"asset":"Bitcoin","fields":"close","hours":24,"interval":"1h"}` | 0 |

## Reading forecast output

Summary mode gives direction, directional probability, confidence, expected move and price, typical move, 80% range, turning-point probabilities and per-horizon rows. Full mode adds `ret`, `price`, `dir`, `excursion`, ensemble disagreement and `turn` metrics. The distribution is the product; a low-confidence directional lean does not imply narrow uncertainty.

`realized_scores` provides empirical interval coverage, mean PIT rank and mean CRPS. PIT rank near 0.5 alone does not establish calibration; compare interval coverage and examine PIT behavior across observations. Compare CRPS only on a consistent scale and horizon.

## Credits

`list_assets`, `realized_scores` and `market_data` consume no Seneca forecast credits. `latest_forecast` and `forecast_at` consume one forecast credit per delivered forecast; `forecast_history` consumes one per delivered row. Billing uses the same Seneca credits as REST forecast retrieval. Avoid duplicate requests and use bounded history queries. Exhausted credits return an error with a billing link.

[Authentication](authentication.md) · [Agent workflows](../workflows/README.md)
