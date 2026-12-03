# Seneca MCP agent instructions

Use [the canonical Seneca agent instructions](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/AGENTS.md) and [forecast skill](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/skills/seneca-forecasts/SKILL.md) for interpretation.

For this repository, follow the [MCP tool reference](docs/forecast-tools.md). The gateway documents six tools: list_assets, latest_forecast, forecast_at, forecast_history, realized_scores and market_data. Use market_data for actual bars, or the companion REST client for reproducible historical evaluation. Header-based clients use bearer authentication; ChatGPT and Claude.ai custom connectors use OAuth sign-in.

Use free discovery, realized scores and market data first. Retrieve a full forecast once when needed and reuse it across analyses. Ask for a credit budget before historical retrieval. Report as_of, horizon, units and sample counts; distinguish forecast probabilities from realized outcomes. Never commit credentials.

See [workflows](workflows/README.md) and [historical verification](docs/forecast-verification.md).
