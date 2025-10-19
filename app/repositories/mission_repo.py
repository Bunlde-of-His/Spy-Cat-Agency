from typing import List, Optional
from sqlmodel import Session, select
from app.models import Mission, Target


class IMissionRepository:
    """Repository interface for missions."""
    def create_with_targets(self, mission: Mission, targets: list[Target]) -> Mission: ...

    def get(self, mission_id: int) -> Optional[Mission]: ...

    def list(self) -> List[Mission]: ...

    def delete(self, mission: Mission) -> None: ...

    def get_target(self, target_id: int) -> Optional[Target]: ...

    def list_targets_for_mission(self, mission_id: int) -> List[Target]: ...

    def save_target(self, target: Target) -> Target: ...

    def save_mission(self, mission: Mission) -> Mission: ...


class MissionRepository(IMissionRepository):
    """Implementing a database for missions."""
    def __init__(self, session: Session):
        self.session = session

    def create_with_targets(self, mission: Mission, targets: list[Target]) -> Mission:
        self.session.add(mission)
        self.session.flush()
        for t in targets:
            t.mission_id = mission.id
            self.session.add(t)
        self.session.commit()
        self.session.refresh(mission)
        return mission

    def get(self, mission_id: int) -> Optional[Mission]:
        return self.session.get(Mission, mission_id)

    def list(self) -> List[Mission]:
        return self.session.exec(select(Mission)).unique().all()

    def delete(self, mission: Mission) -> None:
        self.session.delete(mission)
        self.session.commit()

    def get_target(self, target_id: int) -> Optional[Target]:
        return self.session.get(Target, target_id)

    def list_targets_for_mission(self, mission_id: int) -> List[Target]:
        return self.session.exec(select(Target).where(Target.mission_id == mission_id)).all()

    def save_target(self, target: Target) -> Target:
        self.session.add(target)
        self.session.commit()
        self.session.refresh(target)
        return target

    def save_mission(self, mission: Mission) -> Mission:
        self.session.add(mission)
        self.session.commit()
        self.session.refresh(mission)
        return mission
