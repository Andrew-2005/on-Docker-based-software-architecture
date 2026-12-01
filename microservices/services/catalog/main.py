from fastapi import FastAPI

app = FastAPI(title="Catalog")


@app.get("/items")
def items():
    return [{"id": 1, "name": "Desk"}, {"id": 2, "name": "Chair"}]
