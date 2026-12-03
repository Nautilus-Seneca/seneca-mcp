# Getting started

1. [Request Seneca credentials](https://nautilus.finance/apply).
2. Choose [Claude Code](claude-code.md), [Codex CLI](codex-cli.md), [Responses API](openai-responses-api.md), or a [custom client](custom-clients.md).
3. Configure `https://api.nautilus.finance/mcp` with bearer authentication.
4. Discover the six tools and call `list_assets` to inspect supported assets, hourly bars, horizons and units (zero credits).
5. Call `realized_scores` for your asset to examine recent calibration (zero credits).
6. Call `latest_forecast` with `detail="full"` for a full distribution across all four horizons (one credit).
7. Retain `as_of`, asset, horizon and units when consuming results.

[Tool reference](forecast-tools.md) · [Workflows](../workflows/README.md)
