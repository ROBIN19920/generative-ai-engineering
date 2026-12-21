from typing import Annotated, Literal, NotRequired, TypedDict
from common import SMARTPHONE_REVIEW, get_llm

class Review(TypedDict):
    key_themes: Annotated[list[str], "Concise themes found in the review"]
    summary: Annotated[str, "Balanced review summary"]
    sentiment: Annotated[Literal["positive", "negative", "mixed"], "Overall sentiment"]
    pros: Annotated[list[str], "Positive product attributes"]
    cons: Annotated[list[str], "Negative product attributes"]
    name: NotRequired[Annotated[str, "Product name"]]

result = get_llm().with_structured_output(Review).invoke(SMARTPHONE_REVIEW)
print(result)
