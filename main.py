# main.py
from fastapi import FastAPI
from app import models
from app.database import engine, Base
from routers import auth, notes

app = FastAPI(title="Note-Taking API", version="1.0")

# create tables
models.Base.metadata.create_all(bind=engine)

# Optional root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the Notes API 🚀"}

# include routers
app.include_router(auth.router)
app.include_router(notes.router)




