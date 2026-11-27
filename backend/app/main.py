from fastapi import FastAPI

app = FastAPI(
    title="Restaurant Intelligence System",
    description="An AI-powered restaurant discovery and recommendation platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {"message": "Restaurant Intelligence API is running!"}