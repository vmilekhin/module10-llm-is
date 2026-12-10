from typing import Literal

from pydantic import BaseModel

from client import chat


class Result(BaseModel):
    category: Literal["noise", "waste", "other"]
    reason: str


m = chat(
    [{"role": "user", "content": "Классифицируй: шум мотора ночью"}],
    format=Result.model_json_schema(),
)
print(Result.model_validate_json(m["content"]))
