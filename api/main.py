
from fastapi import FastAPI

from api.routers import (
    households,
    rooms,
    users,
    object_categories,
    objects,
    instructions,
    instructions_steps,
    images,
    instruction_step_images,
    faqs,
    object_documents
)


app = FastAPI(
    title="DomusHaven API",
    description="API for the DomusHaven household assistant.",
    version="0.1.0"
)

app.include_router(households.router)
app.include_router(rooms.router)
app.include_router(users.router)
app.include_router(object_categories.router)
app.include_router(objects.router)
app.include_router(instructions.router)
app.include_router(instructions_steps.router)
app.include_router(images.router)
app.include_router(instruction_step_images.router)
app.include_router(faqs.router)
app.include_router(object_documents.router)

@app.get("/")
def root():
    return {"message": "Welcome to DomusHaven"}
