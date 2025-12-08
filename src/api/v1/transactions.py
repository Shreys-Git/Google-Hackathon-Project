from fastapi import APIRouter
from config import BaseConfig
from src.service import transaction_service

router = APIRouter(
    prefix="/transactions"
)

config = BaseConfig()

@router.get("/")
async def initiate_transactions():
    kafka_config = transaction_service.read_config()
    transaction_service.produce(config.KAFKA_TOPIC, kafka_config)
    return "Transactions Initiated"
