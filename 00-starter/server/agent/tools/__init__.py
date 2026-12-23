from agent.tools.date_time import date_time_tool
from agent.tools.tools import Tool

# All the tools the agent can use, by name.
TOOLS: dict[str, Tool] = {tool.name: tool for tool in [date_time_tool]}