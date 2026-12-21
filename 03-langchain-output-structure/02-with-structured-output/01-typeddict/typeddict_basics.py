"""TypedDict describes a dict shape for static analysis; it is not runtime validation."""
from typing import Annotated, Literal, NotRequired, TypedDict

class Student(TypedDict):
    name: Annotated[str, "Student's full name"]
    age: NotRequired[int]
    status: Literal["active", "graduated"]

plain_dict = {"name": "Asha Rao", "status": "active"}
student: Student = {"name": "Asha Rao", "status": "active"}
print("ordinary dictionary:", plain_dict)
print("TypedDict value (still a dict):", student)
print("runtime type:", type(student).__name__)
# A type checker can flag a missing/incorrect field; Python itself accepts it.
