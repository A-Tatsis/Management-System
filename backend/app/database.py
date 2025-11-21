from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Path to SQLite DB file
DATABASE_URL = "sqlite:///records.db"

# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # required for SQLite + FastAPI
)

# Create session maker
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for ORM models
Base = declarative_base()
