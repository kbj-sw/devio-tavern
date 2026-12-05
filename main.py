from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()

# インメモリストア
items_db: dict[int, dict] = {}

# Placeholder in-memory user database
users_db: dict[int, dict] = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
}
item_id_counter = 0


class ItemCreate(BaseModel):
    name: str
    price: float
    description: str | None = None


class LoginRequest(BaseModel):
    username: str
    password: str


class User(BaseModel):
    id: int
    name: str
    email: str


VALID_TOKEN = "secret-token-12345"


def verify_token(authorization: str = Header()):
    if authorization != f"Bearer {VALID_TOKEN}":
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/items", status_code=201)
def create_item(item: ItemCreate):
    global item_id_counter
    item_id_counter += 1
    item_data = {"id": item_id_counter, **item.model_dump()}
    items_db[item_id_counter] = item_data
    return item_data


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]


@app.post("/auth/token")
def login(req: LoginRequest):
    if req.username == "testuser" and req.password == "testpass":
        return {"access_token": VALID_TOKEN, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")


@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]


@app.delete("/items/{item_id}", dependencies=[Depends(verify_token)])
def delete_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    deleted = items_db.pop(item_id)
    return {"message": "Item deleted", "item": deleted}
