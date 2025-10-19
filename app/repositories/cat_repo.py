from typing import List, Optional
from sqlmodel import Session, select
from app.models import Cat


class ICatRepository:
    """Repository interface for cats."""

    def create(self, cat: Cat) -> Cat: ...

    def get(self, cat_id: int) -> Optional[Cat]: ...

    def list(self) -> List[Cat]: ...

    def update(self, cat: Cat) -> Cat: ...

    def delete(self, cat: Cat) -> None: ...


class CatRepository(ICatRepository):
    """Implementing a database for cats."""

    def __init__(self, session: Session):
        self.session = session

    def create(self, cat: Cat) -> Cat:
        self.session.add(cat)
        self.session.commit()
        self.session.refresh(cat)
        return cat

    def get(self, cat_id: int) -> Optional[Cat]:
        return self.session.get(Cat, cat_id)

    def list(self) -> List[Cat]:
        return self.session.exec(select(Cat)).all()

    def update(self, cat: Cat) -> Cat:
        self.session.add(cat)
        self.session.commit()
        self.session.refresh(cat)
        return cat

    def delete(self, cat: Cat) -> None:
        self.session.delete(cat)
        self.session.commit()
