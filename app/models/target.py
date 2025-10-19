from typing import Optional
from sqlmodel import SQLModel, Field, Relationship


class Target(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    mission_id: int = Field(foreign_key="mission.id", index=True)
    name: str
    country: str
    notes: str = ""
    completed: bool = Field(default=False)

    mission: "Mission" = Relationship(back_populates="targets")
