from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import text
from sqlalchemy.orm import Session
from .dependencies import get_db
from .models import Restaurant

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
def get_restaurants(db: Session = Depends(get_db)):
    restaurants = db.query(Restaurant).all()
    return restaurants


@app.post("/restaurants")
def create_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db)
):
    db_restaurant = Restaurant(**restaurant.model_dump())

    db.add(db_restaurant)
    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant

@app.put("/restaurants/{restaurant_id}")
def update_restaurant(
    restaurant_id: int,
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db)
):
    db_restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if db_restaurant is None:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    for key, value in restaurant.model_dump().items():
        setattr(db_restaurant, key, value)

    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant


@app.delete("/restaurants/{restaurant_id}")
def delete_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    db_restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if db_restaurant is None:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    db.delete(db_restaurant)
    db.commit()

    return {"message": "Restaurant deleted successfully"}