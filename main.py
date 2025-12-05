from fastapi import FastAPI
from api.v1.endpoints import transactions
app = FastAPI()
app.include_router(transactions.router)

@app.get("/")
async def root():
    return {"message" : "Welcome to my app"}

