
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
JWT_SECRET = os.getenv("JWT_SECRET")

if not DATABASE_URL or not JWT_SECRET:
    raise ValueError("DATABASE_URL or JWT_SECRET not set in .env")
