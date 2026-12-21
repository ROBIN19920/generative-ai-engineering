from pydantic import BaseModel, Field
from common import get_llm

class Review(BaseModel):
    product: str = Field(description="Product name")
    rating: int = Field(ge=1, le=5)
    summary: str

print(get_llm().with_structured_output(Review).invoke("Phone Z: five stars; bright screen."))
