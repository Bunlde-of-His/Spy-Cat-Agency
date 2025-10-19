from fastapi import APIRouter, Depends, Path, status
from sqlmodel import Session
from app.db.session import get_session
from app.schemas.cat import CatCreate, CatRead, CatUpdateSalary
from app.services.cat_service import CatService

router = APIRouter(prefix="/cats", tags=["cats"])


@router.post("", response_model=CatRead, status_code=status.HTTP_201_CREATED)
def create_cat(payload: CatCreate, session: Session = Depends(get_session)):
    """
    Create a cat. Validates the breed via TheCatAPI..
    """
    service = CatService(session)
    return service.create(payload.dict())


@router.get("", response_model=list[CatRead])
def list_cats(session: Session = Depends(get_session)):
    """
    Get a list of all cats.
    """
    return CatService(session).list()


@router.get("/{cat_id}", response_model=CatRead)
def get_cat(cat_id: int = Path(..., ge=1), session: Session = Depends(get_session)):
    """
    Get one cat by ID.
    """
    return CatService(session).get(cat_id)


@router.patch("/{cat_id}", response_model=CatRead)
def update_salary(cat_id: int, payload: CatUpdateSalary, session: Session = Depends(get_session)):
    """
    Update the cat's salary.
    """
    return CatService(session).update_salary(cat_id, payload.salary)


@router.delete("/{cat_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cat(cat_id: int, session: Session = Depends(get_session)):
    """
    Delete the cat if not on an active mission.
    """
    CatService(session).delete(cat_id)
    return None
