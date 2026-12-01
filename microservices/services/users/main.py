from fastapi import FastAPI, HTTPException

app = FastAPI(title="Users")
users = {1: {"id": 1, "email": "student@example.com"}}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return users[user_id]
