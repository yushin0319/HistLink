"""Database connection and session management"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.config import settings


def engine_url(url: str) -> str:
    """接続 URL にドライバ psycopg2 を明示する。

    SQLAlchemy 2.1 から postgresql:// の既定のドライバが psycopg (版 3) になり、
    psycopg2 だけを入れた環境では create_engine が import で落ちるため。
    """
    for prefix in ("postgresql://", "postgres://"):
        if url.startswith(prefix):
            return "postgresql+psycopg2://" + url[len(prefix) :]
    return url


# Create database engine
engine = create_engine(
    engine_url(settings.database_url),
    pool_pre_ping=True,  # Check connection health before using
    echo=False,  # Set to True for SQL query logging
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class for models
Base = declarative_base()


def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
