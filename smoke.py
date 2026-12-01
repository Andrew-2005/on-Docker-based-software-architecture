import argparse
import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from uuid import uuid4


def request(base, path, expected_status, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = Request(base + path, data=data, headers={"Content-Type": "application/json"})
    try:
        response = urlopen(req, timeout=10)
    except HTTPError as error:
        response = error

    with response:
        body = json.load(response)
        assert response.status == expected_status, (path, response.status, body)
        return body


def monolith(base):
    assert request(base, "/health", 200) == {"status": "ok"}
    product = {"name": f"Desk {uuid4().hex[:8]}", "price": 199.9}
    created = request(base, "/products", 201, product)
    assert isinstance(created["id"], int)
    assert {"id": created["id"], **product} in request(base, "/products", 200)
    request(base, "/products", 422, {"name": "", "price": 1})
    request(base, "/products", 422, {"name": "Desk", "price": -1})


def hexagonal(base):
    order = {"sku": "ABC", "qty": 2}
    created = request(base, "/orders", 201, order)
    assert request(base, f"/orders/{created['id']}", 200) == {"id": created["id"], **order}
    request(base, "/orders/missing", 404)
    request(base, "/orders", 422, {"sku": "ABC", "qty": 0})


def microservices(base):
    assert request(base, "/catalog/items", 200)[0] == {"id": 1, "name": "Desk"}
    assert request(base, "/users/1", 200)["email"] == "student@example.com"
    assert request(base, "/orders", 201, {"userId": 1, "itemId": 1, "qty": 1})["id"] > 0
    for prefix, path in [("catalog", "/items"), ("users", "/users/{user_id}"), ("orders", "/orders")]:
        assert path in request(base, f"/{prefix}/openapi.json", 200)["paths"]


CHECKS = {
    "monolith": (monolith, 8080),
    "hexagonal": (hexagonal, 8081),
    "microservices": (microservices, 8080),
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("project", choices=CHECKS)
    parser.add_argument("--port", type=int)
    args = parser.parse_args()
    check, default_port = CHECKS[args.project]
    check(f"http://127.0.0.1:{args.port or default_port}")
    print(f"OK: {args.project}")
