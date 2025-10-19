from pydantic import BaseModel, constr, conint, Field


class CatCreate(BaseModel):
    """
    A diagram for creating a new spy cat.
    Responsible for input data and its validation.
    """
    name: constr(strip_whitespace=True, min_length=1) = Field(..., description="Cat`s Name")
    years_of_experience: conint(ge=0) = Field(..., description="Years of Experience ")
    breed: constr(strip_whitespace=True, min_length=1) = Field(...,
                                                               description="Cat`s Breed")
    salary: conint(ge=0) = Field(..., description="Cat`s Salary")


class CatRead(BaseModel):
    """
    API response scheme for getting information about a cat.
    """
    id: int
    name: str
    years_of_experience: int
    breed: str
    salary: int

    class Config:
        from_attributes = True


class CatUpdateSalary(BaseModel):
    """
    A scheme for updating only the cat's salary.
    """
    salary: conint(ge=0) = Field(..., description="New Cat`s Salary")
