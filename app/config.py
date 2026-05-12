from dotenv import load_dotenv
import os

load_dotenv()

JWT_SECRET = os.getenv("JWT_SECRET")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")

REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = int(os.getenv("REDIS_PORT"))

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MAX_CONCURRENT_CALLS = int(os.getenv("MAX_CONCURRENT_CALLS", 2))
