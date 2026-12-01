import psycopg

from core.orders import Order


class PostgresOrders:
    def __init__(self, **connection_settings):
        self.connection_settings = connection_settings

    def connect(self):
        return psycopg.connect(**self.connection_settings, connect_timeout=5)

    def initialize(self) -> None:
        with self.connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    id text PRIMARY KEY,
                    sku text NOT NULL,
                    qty numeric NOT NULL CHECK (qty > 0 AND qty = trunc(qty))
                )
            """)

    def create(self, order: Order) -> str:
        with self.connect() as connection:
            connection.execute(
                "INSERT INTO orders (id, sku, qty) VALUES (%s, %s, %s)",
                (order.id, order.sku, order.qty),
            )
        return order.id

    def get_by_id(self, order_id: str) -> Order | None:
        with self.connect() as connection:
            row = connection.execute(
                "SELECT id, sku, qty FROM orders WHERE id = %s", (order_id,)
            ).fetchone()
        if row is None:
            return None
        return Order(id=row[0], sku=row[1], qty=int(row[2]))
