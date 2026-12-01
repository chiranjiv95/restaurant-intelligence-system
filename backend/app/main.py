from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from .dependencies import get_db
from .routers.restaurants import router as restaurant_router


app = FastAPI(
    title="Restaurant Intelligence System",
    description="An AI-powered restaurant discovery and recommendation platform",
    version="0.1.0"
)

app.include_router(restaurant_router)

@app.get("/health/db")
def check_database(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))
    return {"database": "connected", "result": result.scalar()}

@app.get("/")
def home():
    return {"message": "Restaurant Intelligence API is running!"}

