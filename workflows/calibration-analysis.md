# Calibration analysis

Evaluate the available one-week track record by horizon.

## Agent prompt

> Call realized_scores(asset="Ethereum", recent_rows=24). For each horizon, compare empirical 50%, 80% and 90% coverage against nominal coverage in percentage points. Report mean PIT rank and mean CRPS; explain why mean PIT near 0.5 is insufficient to establish calibration. Inspect the newest scored rows for misses and report sample counts if available. Do not infer missing counts or use unrelated horizons.

## Forecast-credit budget

0 forecast credits. Actual charges depend on forecasts delivered.

## Expected output

Coverage table, calibration gaps, PIT/CRPS summary and recent observations.

[Tool reference](../docs/forecast-tools.md) · [All workflows](README.md)
