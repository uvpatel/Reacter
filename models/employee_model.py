from pydantic import BaseModel, Field
from typing import List, Dict, Optional
import re

class Employee(BaseModel):
    e_name = Field (
        ..., # required field
        min_length=3,
        max_length=50,
        description="Employee Name must be between 3 and 50 characters long",
        example="John Doe"
    )
    e_id: int
    salary: float = Field(
        ...,
        ge=100000000, # greater than
    )
    e_age: int
    e_role: str



E_data = {
    'e_name': 'John Doe',
    'e_id': 123,
    'e_salary': 50000.0,
    'e_age': 30,
    'e_role': 'Software Engineer'
}


employee = Employee(**E_data)

print(employee)
