from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Annotated, Literal, Optional

class UpdateStudent(BaseModel):
    name : Annotated[Optional[str], Field(default=None)]
    gender : Annotated[Optional[Literal['Male', 'Female', 'Other']], Field(default=None)]
    age : Annotated[Optional[int], Field(default=None, gt=0, lt=120)]
    phone : Annotated[Optional[str], Field(default=None, pattern="^[0-9]{10}$")]
    email : Annotated[Optional[EmailStr], Field(default=None)]
    city : Annotated[Optional[str], Field(default=None)]

    @field_validator('name')
    @classmethod
    def name_validator(cls, name):
        return name.strip().title()

    @field_validator('city')
    @classmethod
    def city_validator(cls, city):
        return city.strip().capitalize()