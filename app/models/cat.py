from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
from pydantic import constr, conint


class Cat(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: constr(strip_whitespace=True, min_length=1)
    years_of_experience: conint(ge=0) = 0
    breed: constr(strip_whitespace=True, min_length=1)
    salary: conint(ge=0) = 0

    mission: Optional["Mission"] = Relationship(back_populates="cat")
