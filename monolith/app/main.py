from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.application.products import CreateProduct, ListProducts
from app.infrastructure.products import PostgresProducts
from app.presentation.routes import product_routes

repository = PostgresProducts()


@asynccontextmanager
async def lifespan(_app):
    repository.migrate()
    yield


app = FastAPI(title="Layered Monolith", lifespan=lifespan)
app.include_router(product_routes(CreateProduct(repository), ListProducts(repository)))
