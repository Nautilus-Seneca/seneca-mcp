import os
from openai import OpenAI

client = OpenAI()
response = client.responses.create(
    model=os.getenv("OPENAI_MODEL", "gpt-5"),
    tools=[{
        "type": "mcp",
        "server_label": "seneca",
        "server_url": "https://api.nautilus.finance/mcp",
        "headers": {"Authorization": f"Bearer {os.environ['SENECA_API_KEY']}"},
        "allowed_tools": ["list_assets", "realized_scores"],
        "require_approval": "never",
    }],
    input="Call list_assets and report the supported assets, horizons and units. Do not request forecasts.",
)
print(response.output_text)
