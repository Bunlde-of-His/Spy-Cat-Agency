from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class Mission(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    completed: bool = Field(default=False)
    cat_id: Optional[int] = Field(default=None, foreign_key="cat.id")

    cat: Optional["Cat"] = Relationship(back_populates="mission")
    targets: List["Target"] = Relationship(
        back_populates="mission",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )
