# Custom MCP clients

Connect to `https://api.nautilus.finance/mcp` using Streamable HTTP and an Authorization bearer header. Initialize the MCP session, discover tools using `tools/list`, inspect the returned input schemas, and call selected tools with schema-conformant arguments.

The [Python discovery client](../examples/python/discover.py) uses the MCP SDK to initialize a session and print available tool definitions.

```bash
python -m pip install -r examples/python/requirements.txt
python examples/python/discover.py
```

[MCP specification](https://modelcontextprotocol.io/) · [Authentication](authentication.md)

The gateway is stateless and returns JSON over Streamable HTTP. Its reported name is `Seneca Forecasts`. Call `list_assets` first; see the [six tool signatures](forecast-tools.md). ChatGPT and Claude.ai custom connectors use [OAuth sign-in](oauth-connectors.md); public directory listings are not yet available.
