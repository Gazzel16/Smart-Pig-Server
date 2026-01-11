from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

# Load .env variables
# load_dotenv()

# DATABASE_URL = os.getenv("DATABASE_URL")

# Create the SQLAlchemy engine
# engine = create_engine(DATABASE_URL)

#for tesing im using sqlite
DATABASE_URL = "sqlite:///./smart_pig.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# Create session with DB
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class to define models
Base = declarative_base()

def get_db():
    """
    Provides a SQLAlchemy session to FastAPI routes
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()