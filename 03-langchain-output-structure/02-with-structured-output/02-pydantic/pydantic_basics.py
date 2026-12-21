"""Pydantic student model: runtime validation, parsing, and serialization."""
from typing import Optional
from pydantic import BaseModel, EmailStr, Field

class Student(BaseModel):
    name: str = "Unknown Student"
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(default=0.0, gt=0, lt=10, description="Grade point average, greater than 0 and less than 10")

payload = {"name": "Asha Rao", "age": "21", "email": "asha@example.com", "cgpa": "8.7"}
student = Student(**payload)
print("model:", student)
print("coerced age type:", type(student.age).__name__)
print("dictionary:", student.model_dump())
print("JSON:", student.model_dump_json())
print("default name:", Student(email="new@example.com").name)
