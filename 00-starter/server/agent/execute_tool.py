from pydantic import ValidationError

from agent.tools import TOOLS


# The model asked for a tool. We look it up, check its arguments and run it.
# Whatever happens, the model gets text back, so it can tell the user.
def execute_tool(name: str, args: dict) -> str:
    tool = TOOLS.get(name)
    if tool is None:
        return f"Unknown tool: {name}"

    try:
        checked_args = tool.args.model_validate(args)
    except ValidationError as error:
        return f"Invalid arguments for {name}: {error}"

    return str(tool.execute(checked_args))
