from contextlib import asynccontextmanager
from os import getenv

from fastapi import FastAPI

from adapters.db.orders import PostgresOrders
from adapters.file.orders import CsvOrders
from adapters.http.routes import order_routes
from core.orders import CreateOrder, GetOrder


def repository_from_env() -> PostgresOrders | CsvOrders:
    adapter = getenv("REPO_ADAPTER", "db")
    if adapter == "file":
        return CsvOrders(getenv("CSV_PATH", "/data/orders.csv"))
    if adapter == "db":
        return PostgresOrders(
            host=getenv("DB_HOST", "db"),
            port=getenv("DB_PORT", "5432"),
            dbname=getenv("DB_NAME", "orders"),
            user=getenv("DB_USER", "orders"),
            password=getenv("DB_PASS", "orders"),
        )
    raise ValueError("REPO_ADAPTER must be db or file")


repository = repository_from_env()


@asynccontextmanager
async def lifespan(_app):
    repository.initialize()
    yield


app = FastAPI(title="Hexagonal Orders", lifespan=lifespan)
app.include_router(order_routes(CreateOrder(repository), GetOrder(repository)))
