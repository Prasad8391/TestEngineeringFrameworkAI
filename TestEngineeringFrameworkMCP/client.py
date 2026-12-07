import asyncio

from mcp import ClientSession
from mcp.client.stdio import stdio_client
from mcp.client.stdio import StdioServerParameters


async def main():

    params = StdioServerParameters(
        command="python",
        args=["server.py"]
    )

    async with stdio_client(params) as (
        read,
        write
    ):

        async with ClientSession(
            read,
            write
        ) as session:

            await session.initialize()

            with open(
                r"C:\Users\BGH40087\OneDrive - Capgemini\Documents\TestEngineeringFrameworkMCP\requirements\testcasesrequirement.txt",
                "r",
                encoding="utf-8"
            ) as f:

                req = f.read()

            result = await session.call_tool(
                "generate_test_assets",
                {
                    "requirement": req
                }
            )

            print(
                result.content[0].text
            )


if __name__ == "__main__":
    asyncio.run(main())