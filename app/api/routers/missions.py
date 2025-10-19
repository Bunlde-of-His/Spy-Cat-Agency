from fastapi import APIRouter, Depends, status, Path
from sqlmodel import Session
from app.db.session import get_session
from app.schemas.mission import (
    MissionCreate,
    MissionRead,
    AssignCatPayload,
    TargetUpdatePayload,
    TargetRead
)
from app.services.mission_service import MissionService

router = APIRouter(prefix="/missions", tags=["missions"])


@router.post("", response_model=MissionRead, status_code=status.HTTP_201_CREATED)
def create_mission(payload: MissionCreate, session: Session = Depends(get_session)):
    """
    Create a mission with objectives 1-3 targets and optionally assign a cat upon creation.
    """
    service = MissionService(session)
    return service.create(payload.cat_id, [t.dict() for t in payload.targets])


@router.patch("/{mission_id}/targets/{target_id}/complete", response_model=TargetRead)
def complete_target(
        mission_id: int,
        target_id: int,
        session: Session = Depends(get_session),
):
    """
    Set mission as completed.
    """
    return MissionService(session).update_target(mission_id, target_id, notes=None, completed=True)


@router.get("", response_model=list[MissionRead])
def list_missions(session: Session = Depends(get_session)):
    """
    Get a list of all missions.
    """
    return MissionService(session).list()


@router.get("/{mission_id}", response_model=MissionRead)
def get_mission(mission_id: int = Path(..., ge=1), session: Session = Depends(get_session)):
    """
    Get mission by ID.
    """
    return MissionService(session).get(mission_id)


@router.delete("/{mission_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_mission(mission_id: int, session: Session = Depends(get_session)):
    """
    Delete the mission if it is not assigned to the cat.
    """
    MissionService(session).delete(mission_id)
    return None


@router.post("/{mission_id}/unassign", response_model=MissionRead)
def unassign_cat_from_mission(
        mission_id: int,
        session: Session = Depends(get_session),
):
    """
    Unassign the cat from the mission.
    """
    return MissionService(session).unassign_cat(mission_id)


@router.post("/{mission_id}/assign", response_model=MissionRead)
def assign_cat_to_mission(mission_id: int, payload: AssignCatPayload, session: Session = Depends(get_session)):
    """
    Assign a cat to a mission.
    """
    return MissionService(session).assign_cat(mission_id, payload.cat_id)


@router.patch("/{mission_id}/targets/{target_id}", response_model=TargetRead)
def update_target(
        mission_id: int,
        target_id: int,
        payload: TargetUpdatePayload,
        session: Session = Depends(get_session),
):
    """
    Update notes on a goal or mark a goal as completed.
    """
    return MissionService(session).update_target(mission_id, target_id, payload.notes, payload.completed)
