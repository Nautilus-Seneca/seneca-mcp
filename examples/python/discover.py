import asyncio
import os
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    headers = {"Authorization": f"Bearer {os.environ['SENECA_API_KEY']}"}
    async with streamablehttp_client("https://api.nautilus.finance/mcp", headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            cursor = None
            while True:
                result = await session.list_tools(cursor=cursor)
                for tool in result.tools:
                    print(tool.model_dump_json(indent=2))
                cursor = result.nextCursor
                if not cursor:
                    break

if __name__ == "__main__":
    asyncio.run(main())
