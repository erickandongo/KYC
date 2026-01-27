from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

# Database path relative to project root (parent of app directory)
DB_PATH = BASE_DIR.parent / "kyc.db"
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DB_PATH.as_posix()}")




# import os
# from dotenv import load_dotenv, dotenv_values
# from pathlib import Path


# # Load .env file
# BASE_DIR = Path(__file__).resolve().parent.parent
# env_path = BASE_DIR / ".env"
# print(env_path)

# load_dotenv(BASE_DIR /  ".env")


# # Read variables from .env
# DATABASE_URL = os.getenv("DATABASE_URL")
# DEBUG = os.getenv("DEBUG", "False") == "True"

# print("DATABASE_URL =", DATABASE_URL)  

# def main():
#     print(DATABASE_URL)

# if __name__ == "__main__":
#         main()