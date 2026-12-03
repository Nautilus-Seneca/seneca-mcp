# Quantitative research

Compare cross-asset distributions and define a reproducible historical study.

## Agent prompt

> Call list_assets. Retrieve latest_forecast(detail="full") once each for Bitcoin, Ethereum and Solana. Call realized_scores for each. Compare only matching as_of timestamps and horizons, or identify timestamp mismatches. Rank uncertainty using comparable return intervals, not USD price ranges. Compare directional probability, expected return, dispersion, skew and calibration. Propose a historical evaluation using forecast_history with a bounded num and forecast_at for specific bars, matching resolved outcomes by horizon. Do not run additional charged calls without a separate budget.

## Forecast-credit budget

3 forecast credits for the initial comparison. Actual charges depend on forecasts delivered.

## Expected output

Cross-asset table, uncertainty comparison and historical evaluation plan.

[Tool reference](../docs/forecast-tools.md) · [All workflows](README.md)
