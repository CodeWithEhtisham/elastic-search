from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Elastic Search API",
    description="A simple FastAPI application",
    version="1.0.0"
)


class HealthResponse(BaseModel):
    status: str
    message: str


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    quantity: int = 1


@app.get("/")
async def root():
    return {"message": "Welcome to the Elastic Search API"}


@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(status="healthy", message="Service is running")


@app.get("/items/{item_id}")
async def get_item(item_id: int):
    return {"item_id": item_id, "name": f"Item {item_id}"}


@app.post("/items")
async def create_item(item: Item):
    return {"message": "Item created", "item": item}

