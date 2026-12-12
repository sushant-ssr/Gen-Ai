from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 1. Define the data model for your resource (e.g., an Item/Student/Book)
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float

# Fake database (a simple Python dictionary storing items by ID)
items_db: dict[int, Item] = {}


# --- CREATE (POST) ---
@app.post("/items/{item_id}", status_code=201)
def create_item(item_id: int, item: Item):
    if item_id in items_db:
        raise HTTPException(status_code=400, detail="Item ID already exists")
    items_db[item_id] = item
    return {"message": "Item created", "item_id": item_id, "data": item}


# --- READ ALL (GET) ---
@app.get("/items/")
def read_all_items():
    return items_db


# --- READ ONE BY ID (GET) ---
@app.get("/items/{item_id}")
def read_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "data": items_db[item_id]}


# --- UPDATE (PUT) ---
@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: Item):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id] = updated_item
    return {"message": "Item updated", "item_id": item_id, "data": updated_item}


# --- DELETE (DELETE) ---
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    deleted = items_db.pop(item_id)
    return {"message": "Item deleted", "item_id": item_id, "deleted_data": deleted}
