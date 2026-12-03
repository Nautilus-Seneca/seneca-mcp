![Seneca MCP: Connect intelligence to your agent stack](assets/hero.svg)

Seneca MCP connects frontier reasoning models, coding agents, quantitative systems, and financial applications to probabilistic market intelligence from Nautilus Labs.

[Website](https://nautilus.finance) · [Request Early Access](https://nautilus.finance/apply) · [Developer Community](https://github.com/orgs/Nautilus-Seneca/discussions) · [Contact](mailto:contact@nautilus.finance)

## Get started

| Integration | Quickstart | Research |
| :--- | :--- | :--- |
| Anthropic Claude Code | [Connect Claude Code](docs/claude-code.md) | [Read article](https://www.tomserres.com/p/plugging-seneca-into-claude-code) |
| OpenAI Codex CLI | [Connect Codex](docs/codex-cli.md) | [Read article](https://www.tomserres.com/p/autonomous-quant-agents-grounding) |
| OpenAI Responses API | [Connect a reasoning agent](docs/openai-responses-api.md) | [Read article](https://www.tomserres.com/p/autonomous-quant-agents-grounding) |
| ChatGPT / Claude.ai | [Connect using OAuth](docs/oauth-connectors.md) | Custom connectors |
| Custom MCP clients | [Connect your application](docs/custom-clients.md) | [MCP specification](https://modelcontextprotocol.io/) |

### Hosted MCP gateway

```text
https://api.nautilus.finance/mcp
```

Remote Streamable HTTP over HTTPS. Access requires authorized Seneca credentials. [Request access](https://nautilus.finance/apply) or see [Authentication](docs/authentication.md).

![Seneca hosted MCP integration architecture](assets/mcp-architecture.svg)

## Available MCP tools

| Tool | Purpose | Forecast credits |
|---|---|---:|
| `list_assets` | Supported assets, bars, horizons, units and glossary | 0 |
| `latest_forecast` | Latest forecast, summary or full distribution | 1 |
| `forecast_at` | Forecast published on a specified bar | 1 |
| `forecast_history` | Historical forecast rows, up to 168 per request | 1 per row |
| `realized_scores` | One week of calibration and scoring by horizon | 0 |
| `market_data` | Actual hourly or 15-minute market bars | 0 |

Bitcoin, Ethereum and Solana forecasts are published once per hourly bar, normally within about two minutes of close. Each forecast covers four horizons (1–4 hours). Start with `list_assets` and use `realized_scores` to inspect recent calibration at no forecast-credit cost.

[Full tool reference](docs/forecast-tools.md) · [Agent workflows](workflows/README.md)

## Developer resources

| Resource | Description |
| :--- | :--- |
| [Getting started](docs/getting-started.md) | Connect, discover tools, retrieve forecasts |
| [Forecast tools](docs/forecast-tools.md) | Tool signatures, forecast fields, units and billing |
| [Examples](examples/README.md) | Client configuration and Python integration |
| [Agent workflows](workflows/README.md) | Market research, calibration and risk analysis |
| [Troubleshooting](docs/troubleshooting.md) | Connection and authentication diagnostics |
| [Forecast examples](https://github.com/Nautilus-Seneca/forecast-examples) | Forecast data and evaluation examples |

## Developer community & support

Join the [Nautilus Labs developer community](https://github.com/orgs/Nautilus-Seneca/discussions) for integration questions, quantitative research, forecast interpretation and projects built with Seneca.

| Resource | Purpose |
| :--- | :--- |
| [Developer support & troubleshooting](https://github.com/Nautilus-Seneca/seneca-mcp/discussions/11) | Authentication, connectivity, credits and diagnostic guidance |
| [Claude Code discussion](https://github.com/Nautilus-Seneca/seneca-mcp/discussions/2) | Terminal integration and research prompts |
| [OpenAI & Codex discussion](https://github.com/Nautilus-Seneca/seneca-mcp/discussions/3) | Reasoning agents and coding workflows |
| [Forecast intelligence](https://github.com/Nautilus-Seneca/seneca-mcp/discussions/4) | Understanding probabilistic forecast objects |
| [Built with Seneca](https://github.com/Nautilus-Seneca/seneca-mcp/discussions/7) | Share applications, research and integrations |
| [Feature requests](https://github.com/Nautilus-Seneca/seneca-mcp/discussions/10) | Suggest new capabilities and developer resources |

For reproducible repository bugs, open an [issue](https://github.com/Nautilus-Seneca/seneca-mcp/issues). For general integration questions, start a [discussion](https://github.com/orgs/Nautilus-Seneca/discussions). Remove credentials and confidential data before posting.

## Agent skills & context

- [Seneca agent instructions](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/AGENTS.md): forecast interpretation, connectivity, units and timing.
- [Seneca Forecasts skill](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/skills/seneca-forecasts/SKILL.md): reusable agent context.
- [Seneca Python client](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/seneca.py): REST retrieval and outcome matching.

## Quantitative research & verification

Use MCP for agent-native forecast research and actual market data retrieval. Use the companion Python REST examples for reproducible historical evaluation against market data.

| Research workflow | Runnable Python example |
|---|---|
| [Binary direction](workflows/binary-direction.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/01_binary_direction.py) |
| [Trend turn picker](workflows/trend-turn-picker.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/02_trend_turn_picker.py) |
| [Quantile calibration](workflows/quantile-calibration.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/03_quantile_calibration.py) |
| [Barrier touches and excursions](workflows/barrier-touch-excursions.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/04_barrier_touch_excursions.py) |
| [Volatility and tails](workflows/volatility-and-tails.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/05_volatility_and_tails.py) |
| [Skew and asymmetry](workflows/skew-and-asymmetry.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/06_skew_and_asymmetry.py) |
| [Point forecast and model uncertainty](workflows/point-forecast-and-uncertainty.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/07_point_forecast_and_uncertainty.py) |
| [Prediction market event probabilities](workflows/prediction-markets.md) | [Python example](https://github.com/Nautilus-Seneca/forecast-examples/blob/main/examples/08_prediction_markets.py) |

[Forecast verification guide](docs/forecast-verification.md) · [All agent workflows](workflows/README.md)

## Forecast intelligence

Seneca produces structured probabilistic forecasts rather than isolated point predictions.

| Component | Intelligence |
| :--- | :--- |
| Direction | Probability of positive or negative movement |
| Magnitude | Expected movement and potential ranges |
| Distribution | Quantiles and prediction intervals |
| Trajectory | Level-touch and turning-point probabilities |
| Uncertainty | Dispersion and tail behavior |
| Verification | Historical evaluation and calibration |

MCP exposes forecasts and verification metrics, not Nautilus trading positions, signals or strategy parameters. The underlying forecast intelligence can power research, systematic trading, execution analysis, portfolio construction, hedging, market making and autonomous agents. Downstream systems own their reasoning, authorization, risk and execution logic.

## One architecture. Multiple frontier models.

Nautilus Labs is a frontier AI research lab. Seneca is our unified research and production platform for building, training, validating and deploying market-specific frontier models. Digital assets (BTC, ETH, SOL) are in production. The architecture is designed to extend across equities (ES, NQ, RTY, YM futures), commodities, rates, FX and additional asset classes.

**Asset-class agnostic architecture. Market-specific models.**

## Research & publications

- [Autonomous Quant Agents: Powering OpenAI Responses API and Codex CLI with Seneca](https://www.tomserres.com/p/autonomous-quant-agents-grounding) · November 19, 2026
- [Plugging Seneca into Claude Code: Native Probabilistic Intelligence in Your Terminal](https://www.tomserres.com/p/plugging-seneca-into-claude-code) · November 18, 2026

## Build with Nautilus Labs

[Request Early Access](https://nautilus.finance/apply) · [Enterprise & research inquiries](mailto:contact@nautilus.finance) · [Organization homepage](https://github.com/Nautilus-Seneca)

Copyright © 2026 Nautilus Labs Inc.
