import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Read variables from .env
DATABASE_URL = os.getenv("DATABASE_URL")
DEBUG = os.getenv("DEBUG", "False") == "True"

