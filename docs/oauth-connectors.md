# ChatGPT and Claude.ai custom connectors

Connect Seneca through the custom connector feature in your client, where enabled.

1. Open the client settings for apps or connectors and choose to add a custom MCP connector.
2. Enter `https://api.nautilus.finance/mcp` as the server URL.
3. Complete OAuth sign-in using your Seneca key when prompted.
4. Connect the server and discover the six available tools.
5. Start with `list_assets` and `realized_scores`, or retrieve actual bars using `market_data`. These tools do not consume forecast credits.

Custom connectors are distinct from public directory listings, which are not yet available. Client access and settings depend on the account and workspace configuration.

[Authentication](authentication.md) · [Tool reference](forecast-tools.md) · [Workflows](../workflows/README.md)
