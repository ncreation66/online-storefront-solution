from fastapi import APIRouter
from pydantic import BaseModel
from typing import List


router = APIRouter()


class Storefront(BaseModel):
    id: int
    owner_id: int
    name: str
    slug: str
    theme: str
    is_published: bool


# In-memory mock data for now
STORE_FRONTS: list[Storefront] = []


@router.get("/", response_model=List[Storefront])
async def list_storefronts():
    return STORE_FRONTS


@router.post("/", response_model=Storefront)
async def create_storefront(storefront: Storefront):
    STORE_FRONTS.append(storefront)
    return storefront

