from os import getenv
from pathlib import Path

import psycopg

from app.domain.product import Product


class PostgresProducts:
    def connect(self):
        return psycopg.connect(
            host=getenv("DB_HOST", "db"),
            port=getenv("DB_PORT", "5432"),
            dbname=getenv("DB_NAME", "shop"),
            user=getenv("DB_USER", "shop"),
            password=getenv("DB_PASS", "shop"),
            connect_timeout=5,
        )

    def migrate(self) -> None:
        migration = Path(__file__).with_name("001_products.sql").read_text(encoding="utf-8")
        with self.connect() as connection:
            connection.execute(migration)

    def create(self, product: Product) -> int:
        with self.connect() as connection:
            row = connection.execute(
                "INSERT INTO products (name, price) VALUES (%s, %s) RETURNING id",
                (product.name, product.price),
            ).fetchone()
            return row[0]

    def list(self) -> list[Product]:
        with self.connect() as connection:
            rows = connection.execute("SELECT id, name, price FROM products ORDER BY id")
            return [Product(id=id_, name=name, price=float(price)) for id_, name, price in rows]
