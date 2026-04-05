from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

items: list[Item] = []

class Item(BaseModel):
    text: str
    is_done: bool = False

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI"}

@app.post("/items", response_model=Item, status_code=201)
def create_item(item: Item):
    items.append(item)
    return item

@app.get("/items", response_model=list[Item])
def list_items(limit: int = 10):
    return items[:limit]

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if 0 <= item_id < len(items):
        return items[item_id]
    raise HTTPException(status_code=404, detail=f"Item {item_id} not found")

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item: Item):
    if 0 <= item_id < len(items):
        items[item_id] = item
        return item
    raise HTTPException(status_code=404, detail=f"Item {item_id} not found")

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if 0 <= item_id < len(items):
        removed = items.pop(item_id)
        return {"message": f"Item {item_id} deleted", "item": removed}
    raise HTTPException(status_code=404, detail=f"Item {item_id} not found")