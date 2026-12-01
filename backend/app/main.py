from fastapi import FastAPI 
from pydantic import BaseModel, Field

from sqlalchemy import text
from sqlalchemy.orm import Session
from fastapi import Depends
from .dependencies import get_db

class RestaurantCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    city: str = Field(min_length=2)
    cuisine: list[str] = Field(min_length=1)
    rating: float = Field(ge=0, le=5)

app = FastAPI(
    title="Restaurant Intelligence System",
    description="An AI-powered restaurant discovery and recommendation platform",
    version="0.1.0"
)

@app.get("/health/db")
def check_database(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))
    return {"database": "connected", "result": result.scalar()}

@app.get("/")
def home():
    return {"message": "Restaurant Intelligence API is running!"}

@app.get("/restaurants")
def get_restaurants():
    return [
        {
            "id":1,
            "name":"Spice Garden",
            "city":"Cuttack",
            "cuisine":["Indian", "Chinese"],
            "rating":4.3
        },
        {
            "id":2,
            "name":"Food Junction",
            "city":"Bhubaneshwar",
            "cuisine":["Indian", "Italian"],
            "rating":4.5
        }
    ]


@app.post("/restaurants")
def create_restaurant(restaurant: RestaurantCreate):
    return {
        "message": "Restaurant received successfully",
        "restaurant": restaurant
    }