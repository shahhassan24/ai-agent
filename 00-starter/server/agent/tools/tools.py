from collections.abc import Callable
from dataclasses import dataclass

from pydantic import BaseModel


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    args: type[BaseModel]
    execute: Callable[[BaseModel], str]

    # What the model sees: the name, the description and the schema, never the code.
    def definition(self) -> dict:
        return {
            "type": "function",
            "name": self.name,
            "description": self.description,
            "parameters": self.args.model_json_schema(),
        }

