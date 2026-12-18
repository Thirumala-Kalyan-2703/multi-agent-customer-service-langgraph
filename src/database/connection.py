from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from src.config_loader import config


# 1. Read database URL from YAML
DATABASE_URL = config["database"]["url"]


# 2. Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# 3. Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# 4. Create base class for ORM models
Base = declarative_base()
