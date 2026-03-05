from fastapi import FastAPI

from .database import engine, Base
from .routers import tasks, auth
from . import models
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API de tareas")

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"mensaje": "API de tareas funcionando"}