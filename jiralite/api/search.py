from fastapi import APIRouter, Depends

from jiralite.core.auth import get_current_user
from jiralite.services import search_service


router = APIRouter()


@router.get("/search")
def search(q: str = "", auth=Depends(get_current_user)):
    return search_service.search(q)
