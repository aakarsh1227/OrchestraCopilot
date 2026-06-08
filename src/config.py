import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    HUGGINGFACEHUB_API_TOKEN: str = os.getenv("HUGGINGFACEHUB_API_TOKEN")
    DATABASE_URL: str = os.getenv("DATABASE_URL")
    REDIS_HOST: str = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT: int = int(os.getenv("REDIS_PORT", 6379))
    QDRANT_HOST: str = os.getenv("QDRANT_HOST", "http://localhost:6333")

settings = Settings()
