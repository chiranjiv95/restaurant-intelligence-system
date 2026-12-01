from pydantic import BaseModel, Field, ConfigDict


class RestaurantCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    city: str = Field(min_length=2)
    cuisine: list[str] = Field(min_length=1)
    rating: float = Field(ge=0, le=5)

class RestaurantResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    city: str
    cuisine: list[str]
    rating: float | None