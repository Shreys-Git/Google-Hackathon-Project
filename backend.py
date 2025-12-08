from fastapi import FastAPI
from src.api.v1 import transactions
import uvicorn

app = FastAPI()
app.include_router(transactions.router)

@app.get("/")
async def welcome():
    return "Welcome!"

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)