# Claude Code

Install and authenticate Claude Code, then set `SENECA_API_KEY` using [Authentication](authentication.md).

```bash
claude mcp add --transport http seneca https://api.nautilus.finance/mcp --header "Authorization: Bearer ${SENECA_API_KEY}"
```

Open Claude Code and run `/mcp`. The `seneca` alias should show connected with six tools. Use `claude mcp list` to inspect connections and `claude mcp remove seneca` to remove the configuration. The command may persist the expanded credential locally; never share that configuration. Alternatively use the [project configuration](../examples/claude-code/mcp.json) as `.mcp.json` with the environment variable set.

Try: “Call list_assets, then show Ethereum's calibration this week using realized_scores.” Both tools consume zero Seneca forecast credits. For a full distribution ask “Retrieve the full Bitcoin forecast with quantiles and touch probabilities.”

[Tool reference](forecast-tools.md) · [Workflows](../workflows/README.md) · [Research article](https://www.tomserres.com/p/plugging-seneca-into-claude-code)
