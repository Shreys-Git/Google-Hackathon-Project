from fastapi import APIRouter

from config import BaseConfig

router = APIRouter(
    prefix="/transactions"
)

config = BaseConfig()

@router.get("/")
async def initiate_transactions():
    return "Transactions Initiated" + config.KAFKA_KEY