from fastapi import HTTPException
from sqlmodel import Session
from app.models import Cat
from app.repositories.cat_repo import CatRepository
from app.clients.cat_api import CatApiClient


class CatService:
    """A service layer for business logic related to cats."""

    def __init__(self, session: Session, catapi: CatApiClient | None = None):
        self.repo = CatRepository(session)
        self.catapi = catapi or CatApiClient()

    def create(self, data: dict) -> Cat:
        self.catapi.validate_breed(data["breed"])
        cat = Cat(**data)
        return self.repo.create(cat)

    def get(self, cat_id: int) -> Cat:
        cat = self.repo.get(cat_id)
        if not cat:
            raise HTTPException(status_code=404, detail="Cat not found")
        return cat

    def list(self):
        return self.repo.list()

    def update_salary(self, cat_id: int, salary: int) -> Cat:
        cat = self.get(cat_id)
        cat.salary = salary
        return self.repo.update(cat)

    def delete(self, cat_id: int) -> None:
        cat = self.get(cat_id)
        if cat.mission and not cat.mission.completed:
            raise HTTPException(status_code=409, detail="Cat is assigned to an active mission")
        self.repo.delete(cat)
