# deepwiki_client.py
import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

SERVER_URL = "https://mcp.deepwiki.com/mcp"


async def main():
    async with streamable_http_client(SERVER_URL) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            print("--- Tools exposed by DeepWiki's server ---")
            tools_response = await session.list_tools()
            for tool in tools_response.tools:
                print(f"  {tool.name}: {tool.description}")

            print("\n--- Asking a question about a real repo ---")
            result = await session.call_tool(
                "ask_question",
                {
                    "repoName": "langchain-ai/langchain",
                    "question": "How does the agent executor work?",
                },
            )
            print(result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())