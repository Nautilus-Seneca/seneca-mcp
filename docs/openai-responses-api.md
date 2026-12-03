# OpenAI Responses API

Set `OPENAI_API_KEY` and `SENECA_API_KEY`. The examples default to `gpt-5`; set `OPENAI_MODEL` to override with a remote-MCP-capable model.

```bash
python -m pip install -r examples/openai/requirements.txt
python examples/openai/discover.py
```

The discovery example restricts the agent to zero-credit Seneca tools. To retrieve a forecast and calibration:

```bash
python examples/openai/forecast.py
```

The forecast example permits `latest_forecast` and `realized_scores` and requests one forecast retrieval. Each delivered forecast is charged one Seneca credit; OpenAI API charges are separate. Tool approval is disabled for the allowlisted tools in these examples. Configure approval and request budgets to suit your application.

The OpenAI Agents SDK hosted MCP tool takes the same server URL and bearer header.

[Discovery code](../examples/openai/discover.py) · [Forecast code](../examples/openai/forecast.py) · [Research article](https://www.tomserres.com/p/autonomous-quant-agents-grounding)
