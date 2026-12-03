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
        "allowed_tools": ["latest_forecast", "realized_scores"],
        "require_approval": "never",
    }],
    input="Call latest_forecast once for Solana with detail=summary, and realized_scores for Solana. Compare all four horizons and recent calibration. Do not repeat forecast retrieval.",
)
print(response.output_text)
