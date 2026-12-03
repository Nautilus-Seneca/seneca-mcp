# Codex CLI

Set `SENECA_API_KEY` using [Authentication](authentication.md). Add the following section to `~/.codex/config.toml`, preserving existing settings:

```toml
[mcp_servers.seneca]
url = "https://api.nautilus.finance/mcp"
bearer_token_env_var = "SENECA_API_KEY"
```

Run `codex mcp list` and start a Codex session. Ask Codex to discover available forecast tools and inspect their schemas.

[Configuration file](../examples/codex/config.toml) · [Codex MCP documentation](https://developers.openai.com/codex/mcp) · [Research article](https://www.tomserres.com/p/autonomous-quant-agents-grounding)

Try asking Codex to call `list_assets`, then `realized_scores` for Bitcoin. Both are free of Seneca forecast credits. See the [tool reference](forecast-tools.md).
