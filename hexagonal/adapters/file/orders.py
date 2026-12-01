import csv
from pathlib import Path
from threading import Lock

from core.orders import Order


class CsvOrders:
    def __init__(self, path: str):
        self.path = Path(path)
        self.lock = Lock()

    def initialize(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def create(self, order: Order) -> str:
        with self.lock, self.path.open("a", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(["id", "sku", "qty"])
            writer.writerow([order.id, order.sku, order.qty])
        return order.id

    def get_by_id(self, order_id: str) -> Order | None:
        with self.lock:
            if not self.path.exists():
                return None
            with self.path.open(encoding="utf-8", newline="") as file:
                for row in csv.DictReader(file):
                    if row["id"] == order_id:
                        return Order(id=order_id, sku=row["sku"], qty=int(row["qty"]))
        return None
