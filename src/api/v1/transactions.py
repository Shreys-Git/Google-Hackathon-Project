import uuid

from fastapi import APIRouter
from config import BaseConfig
from src.util import kafka
from src.db import sql_lite

router = APIRouter(
    prefix="/transactions"
)

config = BaseConfig()
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

@router.get("/debug")
async def debug():
    print("THis is a debug point")
    x = 1 + 2
    y = 3 / 2
    return str(x+y)

@router.get("/")
async def initiate_transactions():
    kafka_config = kafka.kafka_config()
    sql_lite.initialize_db()
    kafka.produce(config.KAFKA_TOPIC, kafka_config, "test_key_1", "dummy_value to test" + str(uuid.uuid4()))
    logging.info("Produced new message")
    kafka.consume(config.KAFKA_TOPIC, kafka_config, persist=True)
    logging.info("Starting reading from DB")
    sql_lite.display_messages()

    return "Transactions Initiated"
