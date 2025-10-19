from typing import List, Optional
from pydantic import BaseModel, Field, validator


class TargetIn(BaseModel):
    """
    Description of the goal when creating a mission.
    """
    name: str = Field(..., description="Target name (must be unique within the mission)")
    country: str = Field(..., description="Country where the task is being performed")
    notes: str = Field("", description="Cat notes (initially empty)")
    completed: bool = Field(False, description="Target completion status")


class MissionCreate(BaseModel):
    """
    Input flowchart for creating a new mission with 1-3 objectives
    assigned to a cat.
    """

    cat_id: Optional[int] = Field(
        default=None,
        description="The ID of the cat assigned to the mission"
    )
    targets: List[TargetIn] = Field(
        ...,
        min_items=1,
        max_items=3,
        description="List of mission objectives"
    )

    @validator("targets")
    def validate_targets(cls, v):
        """Checks the number of targets and the uniqueness of their names."""
        if not (1 <= len(v) <= 3):
            raise ValueError("A mission must have between 1 and 3 targets.")

        names = [t.name.strip().lower() for t in v]
        if len(names) != len(set(names)):
            raise ValueError("Target names within a mission must be unique.")

        return v


class TargetRead(BaseModel):
    """
    Output diagram for displaying mission objectives.
    """
    id: int
    name: str
    country: str
    notes: str
    completed: bool

    class Config:
        from_attributes = True


class MissionRead(BaseModel):
    """
    Output diagram for a mission with nested objectives.
    """
    id: int
    completed: bool
    cat_id: Optional[int] = Field(None, description="ID of the cat on the mission")
    targets: List[TargetRead]

    class Config:
        from_attributes = True


class AssignCatPayload(BaseModel):
    """
    Input diagram for assigning a cat to a mission.
    """
    cat_id: int = Field(..., description="The ID of the cat to be assigned")


class TargetUpdatePayload(BaseModel):
    """
    A flow chart for updating notes or marking a goal as completed.
    """
    notes: Optional[str] = Field(None, description="Updated notes")
    completed: Optional[bool] = Field(None, description="Mark goal as completed")
