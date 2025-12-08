from fastapi import FastAPI
from src.api.v1 import transactions

app = FastAPI()
app.include_router(transactions.router)

@app.get("/")
async def welcome():
    return "Welcome!"