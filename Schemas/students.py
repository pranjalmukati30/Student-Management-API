from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Annotated, Literal, Optional

class Student(BaseModel):
    roll_no : Annotated[str, Field(..., description='Roll no. of the Student', examples=['AL001', 'CS005'])]
    name : Annotated[str, Field(..., description='Name of the Student')]
    gender: Annotated[Literal['Male', 'Female', 'Other'], Field(..., description='Gender of the Student')]
    branch : Annotated[Literal['CSE', 'AIML','ME','EC','CE'], Field(..., description='Branch of the Student')]
    cgpa : Annotated[float, Field(..., gt=0, lt=10.0, description='Current CGPA of the Student')]
    age : Annotated[int, Field(..., gt=0, lt=120, description='Age of the Student')]
    phone : Annotated[str, Field(..., pattern="^[0-9]{10}$", description='Phone number of the Student')]
    email : Annotated[EmailStr, Field(..., description='Email-ID of the Student')]
    city : Annotated[str, Field(..., description='City from which Student belongs to')]

    @field_validator('roll_no')
    @classmethod
    def roll_no_validator(cls, roll_no):
        return roll_no.strip().upper()

    @field_validator('name')
    @classmethod
    def name_validator(cls, name):
        return name.strip().title()

    @field_validator('city')
    @classmethod
    def city_validator(cls, city):
        return city.strip().capitalize()