# Troubleshooting

| Symptom | Check |
| :--- | :--- |
| Server not listed | Client configuration location and syntax; restart the client if required |
| 401 or 403 | Credential availability, validity and access entitlements |
| Connection timeout | Network access to `https://api.nautilus.finance/mcp` and TLS connectivity |
| No tools returned | Session initialization, client compatibility and credential entitlements |
| Invalid arguments | Current tool input schema and permitted values |
| Approval requested | Review the requested tool and arguments before authorizing |

For support, contact [Nautilus Labs](mailto:contact@nautilus.finance). Include client version, error code and sanitized diagnostics; omit credentials.

## Seneca tool errors

| Situation | Response |
|---|---|
| Missing or inactive key | HTTP 401; verify your credential |
| Unknown asset | Error names Bitcoin, Ethereum and Solana |
| Unsupported bar | Only `1h` is served |
| Missing forecast at a bar | Check asset and UTC bar label |
| Out of credits | Tool error includes billing link |
| Asset outside plan | Tool error identifies plan and billing link |
