from pydantic import BaseModel, Field, ConfigDict, model_validator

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

class RestaurantUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    city: str | None = Field(default=None, min_length=2)
    cuisine: list[str] | None = Field(default=None, min_length=1)
    rating: float | None = Field(default=None, ge=0, le=5)

    @model_validator(mode="after")
    def reject_null_values(self):
        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                raise ValueError(f"{field_name} cannot be null")

        return self

class RestaurantSearchResponse(BaseModel):
    id: int
    name: str
    city: str
    cuisine: list[str]
    rating: float | None
    distance: float

class RestaurantQuestionRequest(BaseModel):
    question: str = Field(min_length=3)

class RestaurantSource(BaseModel):
    id: int
    name: str
    
class RestaurantQuestionResponse(BaseModel):
    answer: str
    sources: list[RestaurantSource]