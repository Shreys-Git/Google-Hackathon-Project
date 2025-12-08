from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

class BaseConfig(BaseSettings):
    # Kafka
    KAFKA_KEY: Optional[str]
    KAFKA_SECRET: Optional[str]
    KAFKA_TOPIC: Optional[str]

    model_config = SettingsConfigDict(env_file=".env")
