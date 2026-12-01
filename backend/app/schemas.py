from pydantic import BaseModel, Field


class RestaurantCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    city: str = Field(min_length=2)
    cuisine: list[str] = Field(min_length=1)
    rating: float = Field(ge=0, le=5)