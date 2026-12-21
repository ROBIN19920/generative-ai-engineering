from typing import Literal
from pydantic import BaseModel, Field
from common import SMARTPHONE_REVIEW, get_llm

class Review(BaseModel):
    key_themes: list[str] = Field(description="Concise themes found in the review")
    summary: str = Field(description="Balanced review summary")
    sentiment: Literal["positive", "negative", "mixed"] = Field(description="Overall sentiment")
    pros: list[str] = Field(description="Positive product attributes")
    cons: list[str] = Field(description="Negative product attributes")
    name: str | None = Field(default=None, description="Product name when identifiable")

result = get_llm().with_structured_output(Review).invoke(SMARTPHONE_REVIEW)
print(result)
