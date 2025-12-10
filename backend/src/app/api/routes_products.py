from fastapi import APIRouter
from pydantic import BaseModel
from typing import List


router = APIRouter()


class Product(BaseModel):
    id: int
    storefront_id: int
    name: str
    description: str
    price_cents: int
    is_digital: bool = True


PRODUCTS: list[Product] = []


@router.get("/", response_model=List[Product])
async def list_products():
    return PRODUCTS


@router.post("/", response_model=Product)
async def create_product(product: Product):
    PRODUCTS.append(product)
    return product

