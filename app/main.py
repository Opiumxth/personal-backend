from fastapi import FastAPI
from app.db.session import engine
from sqlalchemy import text

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/db-test")
def test_db():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {"result": [row[0] for row in result]}
