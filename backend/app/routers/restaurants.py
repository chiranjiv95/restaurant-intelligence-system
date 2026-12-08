from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ..models import Restaurant, OutboxEvent
from ..schemas import RestaurantCreate, RestaurantResponse, RestaurantUpdate, RestaurantQuestionRequest, RestaurantQuestionResponse
from ..search_service import ask_restaurant_question

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"]
)

@router.get("/", response_model=list[RestaurantResponse], status_code=status.HTTP_200_OK)
def get_restaurants(db: Session = Depends(get_db)):
    restaurants = db.query(Restaurant).all()
    return restaurants


@router.post("/", response_model=RestaurantResponse, status_code=status.HTTP_201_CREATED)
def create_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db)
):
    db_restaurant = Restaurant(**restaurant.model_dump())

    db.add(db_restaurant)
    db.flush()

    outbox_event = OutboxEvent(
        event_type="restaurant.upsert",
        restaurant_id=db_restaurant.id,
        payload={
            "id": db_restaurant.id,
            "name": db_restaurant.name,
            "city": db_restaurant.city,
            "cuisine": db_restaurant.cuisine,
            "rating": float(db_restaurant.rating) if db_restaurant.rating is not None else None
        }
    )

    db.add(outbox_event)
    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant

@router.put("/{restaurant_id}", response_model=RestaurantResponse, status_code=status.HTTP_200_OK)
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

    outbox_event = OutboxEvent(
        event_type="restaurant.upsert",
        restaurant_id=db_restaurant.id,
        payload={
            "id": db_restaurant.id,
            "name": db_restaurant.name,
            "city": db_restaurant.city,
            "cuisine": db_restaurant.cuisine,
            "rating": float(db_restaurant.rating) if db_restaurant.rating is not None else None
        }
    )

    db.add(outbox_event)
    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant


@router.patch("/{restaurant_id}", response_model=RestaurantResponse)
def patch_restaurant(
    restaurant_id: int,
    restaurant: RestaurantUpdate,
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

    update_data = restaurant.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_restaurant, key, value)

    outbox_event = OutboxEvent(
        event_type="restaurant.upsert",
        restaurant_id=db_restaurant.id,
        payload={
            "id": db_restaurant.id,
            "name": db_restaurant.name,
            "city": db_restaurant.city,
            "cuisine": db_restaurant.cuisine,
            "rating": float(db_restaurant.rating) if db_restaurant.rating is not None else None
        }
    )

    db.add(outbox_event)
    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant


@router.delete("/{restaurant_id}", status_code=status.HTTP_204_NO_CONTENT)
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

    outbox_event = OutboxEvent(
        event_type="restaurant.delete",
        restaurant_id=db_restaurant.id,
        payload={
            "id": db_restaurant.id
        }
    )

    db.add(outbox_event)
    db.delete(db_restaurant)
    db.commit()


@router.post(
    "/ask",
    response_model=RestaurantQuestionResponse
)
def ask_restaurant(request: RestaurantQuestionRequest):
    return ask_restaurant_question(request.question)