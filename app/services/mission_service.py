from fastapi import HTTPException
from sqlmodel import Session
from app.models import Mission, Target
from app.repositories.mission_repo import MissionRepository
from app.repositories.cat_repo import CatRepository


class MissionService:
    """Business logic for missions and goals."""

    def __init__(self, session: Session):
        self.repo = MissionRepository(session)
        self.cat_repo = CatRepository(session)

    def create(self, cat_id: int | None, targets_payload: list[dict]) -> Mission:

        if cat_id is not None:
            cat = self.cat_repo.get(cat_id)
            if not cat:
                raise HTTPException(status_code=404, detail="Cat not found")

            active = [m for m in self.repo.list() if m.cat_id == cat.id and not m.completed]
            if active:
                raise HTTPException(status_code=409, detail="Cat already has an active mission")
        else:
            cat = None

        mission = Mission(cat_id=cat.id if cat else None, completed=False)
        targets = [Target(**t) for t in targets_payload]

        return self.repo.create_with_targets(mission, targets)

    def list(self):
        return self.repo.list()

    def get(self, mission_id: int) -> Mission:
        mission = self.repo.get(mission_id)
        if not mission:
            raise HTTPException(status_code=404, detail="Mission not found")
        return mission

    def delete(self, mission_id: int) -> None:

        mission = self.get(mission_id)

        if mission.cat_id is not None:
            raise HTTPException(
                status_code=409,
                detail="Mission assigned to a cat"
            )

        if mission.completed:
            raise HTTPException(
                status_code=409,
                detail="Mission already completed"
            )

        self.repo.delete(mission)

    def assign_cat(self, mission_id: int, cat_id: int) -> Mission:
        mission = self.get(mission_id)
        if mission.completed:
            raise HTTPException(status_code=409, detail="Mission already completed")
        if mission.cat_id:
            raise HTTPException(status_code=409, detail="Mission already has a cat")

        cat = self.cat_repo.get(cat_id)
        if not cat:
            raise HTTPException(status_code=404, detail="Cat not found")

        active = [m for m in self.repo.list() if m.cat_id == cat.id and not m.completed]
        if active:
            raise HTTPException(status_code=409, detail="Cat already has an active mission")

        mission.cat_id = cat.id
        return self.repo.save_mission(mission)

    def update_target(self, mission_id: int, target_id: int, notes: str | None, completed: bool | None) -> Target:
        mission = self.get(mission_id)
        target = self.repo.get_target(target_id)
        if not target or target.mission_id != mission_id:
            raise HTTPException(status_code=404, detail="Target not found in mission")

        if mission.completed:
            raise HTTPException(status_code=409, detail="Mission is completed")
        if target.completed:
            raise HTTPException(status_code=409, detail="Target already completed")

        if notes is not None:
            target.notes = notes
        if completed:
            target.completed = True

        target = self.repo.save_target(target)

        targets = self.repo.list_targets_for_mission(mission_id)
        if all(t.completed for t in targets):
            mission.completed = True
            self.repo.save_mission(mission)

        return target

    def unassign_cat(self, mission_id: int) -> Mission:
        mission = self.get(mission_id)
        if mission.completed:
            raise HTTPException(status_code=409, detail="Cannot unassign cat from a completed mission")
        if mission.cat_id is None:
            raise HTTPException(status_code=409, detail="Mission has no assigned cat")
        mission.cat_id = None
        return self.repo.save_mission(mission)
