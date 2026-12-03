# Authentication

Request credentials at https://nautilus.finance/apply. The gateway uses authorized bearer credentials over HTTPS.

Set `SENECA_API_KEY` in your local environment using your shell or secret manager. For a temporary Bash session, enter the credential without echoing it:

```bash
read -rs -p 'Seneca API key: ' SENECA_API_KEY; echo
export SENECA_API_KEY
```

Do not commit tokens or print them in logs. Use client configuration that resolves environment variables when available. Review access scopes and rotate credentials when needed. OpenAI applications also require a separate `OPENAI_API_KEY`.

The same Seneca API key used for REST works with MCP. Send `Authorization: Bearer <key>` over HTTPS; `x-api-key: <key>` is also accepted. Missing or inactive credentials return HTTP 401. Entitlements and forecast credits are attached to the key.

ChatGPT and Claude.ai custom connectors authenticate through [OAuth sign-in](oauth-connectors.md). Public app directory listings are not yet available.
