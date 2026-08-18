# client.py
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

server_params = StdioServerParameters(
    command="python",
    args=["-m", "mcp_server_calculator"],
)


async def main():
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            print("--- Tools exposed by the server ---")
            tools_response = await session.list_tools()
            for tool in tools_response.tools:
                print(f"  {tool.name}: {tool.description}")

            print("\n--- Calling the calculate tool ---")
            for expression in ["5 + 3", "4 * 7", "sqrt(25) + 2**3", "10 / 0"]:
                result = await session.call_tool("calculate", {"expression": expression})
                print(f"  {expression} = {result.content[0].text}")


if __name__ == "__main__":
    asyncio.run(main())