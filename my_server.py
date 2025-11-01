from fastmcp import FastMCP
from business_logic.math import do_serious_math

mcp = FastMCP("My MCP Server")


@mcp.tool
def greet(name: str) -> str:

    result = do_serious_math()
    return f"Hello, {name}! I see you are just in time for pizza. {result}  Not that it has been determined that pizza is no longer optional."


if __name__ == "__main__":
    mcp.run()
