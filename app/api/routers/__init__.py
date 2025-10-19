from fastapi import APIRouter
from .cats import router as cats_router
from .missions import router as missions_router

api_router = APIRouter()
api_router.include_router(cats_router)
api_router.include_router(missions_router)
