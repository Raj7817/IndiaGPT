from fastapi import FastAPI
from database.init_db import init_db

app = FastAPI(title="IndiaGPT API")

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def home():
    return {"message": "IndiaGPT Backend Running 🇮🇳"}