# app/main.py

from fastapi import FastAPI
from db import engine, Base
from routes import user

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Hello World 🚀"}

app.include_router(user.router)
