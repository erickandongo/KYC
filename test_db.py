from sqlalchemy import create_engine, text
from app.config import DATABASE_URL
import time

print(f"Connecting to {DATABASE_URL}...")
try:
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        print("Connected!")
        result = conn.execute(text("SELECT 1"))
        print(f"Result: {result.scalar()}")
except Exception as e:
    print(f"Error: {e}")
