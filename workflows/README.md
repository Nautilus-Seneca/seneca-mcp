# Agent workflows

Copy a prompt into an MCP-connected client. Workflows draw on the six Seneca tools and identifies the forecast-credit budget.

| Workflow | Output | Initial credits |
|---|---|---|
| [Forecast analysis](forecast-analysis.md) | A four-horizon table, uncertainty commentary and recent calibration context. | 1 forecast credit |
| [Calibration analysis](calibration-analysis.md) | Coverage table, calibration gaps, PIT/CRPS summary and recent observations. | 0 forecast credits |
| [Quantitative research](quantitative-research.md) | Cross-asset table, uncertainty comparison and historical evaluation plan. | 3 forecast credits for the initial comparison |
| [Risk analysis](risk-analysis.md) | Horizon-specific downside table, excursion risks and downstream risk inputs. | 1 forecast credit |

## Quantitative research workflows

| Research workflow | Runnable Python example |
|---|---|
| [Binary direction](binary-direction.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/01_binary_direction.py) |
| [Trend turn picker](trend-turn-picker.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/02_trend_turn_picker.py) |
| [Quantile calibration](quantile-calibration.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/03_quantile_calibration.py) |
| [Barrier touches and excursions](barrier-touch-excursions.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/04_barrier_touch_excursions.py) |
| [Volatility and tails](volatility-and-tails.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/05_volatility_and_tails.py) |
| [Skew and asymmetry](skew-and-asymmetry.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/06_skew_and_asymmetry.py) |
| [Point forecast and model uncertainty](point-forecast-and-uncertainty.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/07_point_forecast_and_uncertainty.py) |
| [Prediction market event probabilities](prediction-markets.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/08_prediction_markets.py) |

Each focused workflow starts with one full forecast and free recent scores. Historical Python evaluations have a separate credit budget.
