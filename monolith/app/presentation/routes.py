from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, FiniteFloat

from app.application.products import CreateProduct, ListProducts
from app.domain.product import InvalidProduct


class ProductInput(BaseModel):
    name: str
    price: FiniteFloat


class ProductOutput(ProductInput):
    id: int


class CreatedProduct(BaseModel):
    id: int


def product_routes(create_product: CreateProduct, list_products: ListProducts) -> APIRouter:
    router = APIRouter()

    @router.get("/health")
    def health():
        return {"status": "ok"}

    @router.get("/products", response_model=list[ProductOutput])
    def list_all():
        return [
            ProductOutput(id=product.id, name=product.name, price=product.price)
            for product in list_products()
        ]

    @router.post("/products", status_code=201, response_model=CreatedProduct)
    def create(body: ProductInput):
        try:
            return CreatedProduct(id=create_product(body.name, body.price))
        except InvalidProduct as error:
            raise HTTPException(status_code=422, detail=str(error)) from error

    return router
