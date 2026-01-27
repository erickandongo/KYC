from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import DATABASE_URL

engine = create_engine(DATABASE_URL)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

base = declarative_base()

def get_db():
    """Dependency to get database session"""
    db = sessionLocal()
    try:
        yield db  # Provides the db session to the route
    finally:
        db.close()  # Always close the session after use