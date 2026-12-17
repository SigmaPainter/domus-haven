
from fastapi import FastAPI

from api.routers import households, rooms


app = FastAPI(
    title="DomusHaven API",
    description="API for the DomusHaven household assistant.",
    version="0.1.0"
)

app.include_router(households.router)
app.include_router(rooms.router)


@app.get("/")
def root():
    return {"message": "Welcome to DomusHaven"}
