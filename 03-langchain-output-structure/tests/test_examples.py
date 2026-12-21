"""Deterministic schema and validation checks; no provider calls."""
import json
import unittest
from pathlib import Path
from pydantic import ValidationError
from email_validator import EmailNotValidError
from pydantic import BaseModel, EmailStr, Field

ROOT = Path(__file__).resolve().parents[1]

class Student(BaseModel):
    name: str = "Unknown Student"
    age: int | None = None
    email: EmailStr
    cgpa: float = Field(default=0.0, gt=0, lt=10)

class Person(BaseModel):
    name: str
    age: int = Field(gt=18)
    city: str

class ExampleTests(unittest.TestCase):
    def test_student_coercion_and_defaults(self):
        student = Student(email="a@example.com", age="20", cgpa="8.5")
        self.assertEqual(student.age, 20)
        self.assertEqual(student.name, "Unknown Student")
        self.assertEqual(student.model_dump()["cgpa"], 8.5)
        self.assertIn('"email":"a@example.com"', student.model_dump_json())

    def test_invalid_email_and_cgpa(self):
        with self.assertRaises(ValidationError):
            Student(email="not-an-email")
        for cgpa in (0, 10):
            with self.subTest(cgpa=cgpa), self.assertRaises(ValidationError):
                Student(email="a@example.com", cgpa=cgpa)

    def test_person_age_constraint(self):
        self.assertEqual(Person(name="A", age=19, city="Pune").age, 19)
        with self.assertRaises(ValidationError):
            Person(name="A", age=18, city="Pune")

    def test_student_json_schema(self):
        schema = json.loads((ROOT / "02-with-structured-output/03-json-schema/student_schema.json").read_text())
        self.assertEqual(schema["type"], "object")
        self.assertEqual(set(schema["required"]), {"name", "age"})
        self.assertEqual(set(schema["properties"]), {"name", "age"})

if __name__ == "__main__":
    unittest.main()
