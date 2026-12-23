from datetime import datetime

from pydantic import BaseModel

from agent.tools.tools import Tool


class NoArgs(BaseModel):
    pass


def get_date_time(args: NoArgs) -> str:
    now = datetime.now().astimezone()
    return f"{now:%A}, {now.isoformat(timespec='seconds')}"


date_time_tool = Tool(
    name="get_date_time",
    description="Get the current date and time",
    args=NoArgs,
    execute=get_date_time,
)


