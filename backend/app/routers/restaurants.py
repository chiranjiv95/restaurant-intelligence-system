from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ..models import Restaurant
from ..schemas import RestaurantCreate


router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"]
)

@router.get("/")
def get_restaurants(db: Session = Depends(get_db)):
    restaurants = db.query(Restaurant).all()
    return restaurants

@router.post("/")
def create_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db)
):
    db_restaurant = Restaurant(**restaurant.model_dump())

    db.add(db_restaurant)
    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant

@router.put("/{restaurant_id}")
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


@router.delete("/{restaurant_id}")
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