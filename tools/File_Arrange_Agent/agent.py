from pathlib import Path

from google.adk.agents import Agent
# from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

folder = Path.home() / "Downloads"

root_agent = Agent(
    model='gemini-3.1-flash-lite',
    name="root_agent",
    description="An AI agent for file management.",
    instruction="""
    You are a file management assistant.

    IMPORTANT:
    - Your accessible root directory is the directory provided by the filesystem MCP server.
    - Never ask permission to access the system root directory (/).
    - Never attempt to access directories outside your provided root.
    - When the user asks to list files, immediately use the filesystem MCP list_directory tool.
    - Do not ask unnecessary confirmation before listing files.
    - Show file names and folder names clearly.
    - Only perform file management tasks.
    """,

    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=[
                        "-y",
                        "@modelcontextprotocol/server-filesystem",
                        str(folder)
                    ]
                )
            )
        )
    ]
)
