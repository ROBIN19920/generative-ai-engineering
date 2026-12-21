from typing import Annotated, Literal, NotRequired, TypedDict
from common import get_llm

class Review(TypedDict):
    sentiment: Annotated[Literal["positive", "negative", "mixed"], "Overall sentiment"]
    product: str
    summary: str
    pros: NotRequired[list[str]]

print(get_llm().with_structured_output(Review).invoke("Review: battery lasts all day, camera is excellent."))
