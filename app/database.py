# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# For SQLite local file DB URL
SQLALCHEMY_DATABASE_URL = "sqlite:///./notes.db"

#create engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

#dependencies for getting  DB session
def get_db():
    """
    Creates a new database session for each request
    and closes it automatically when done.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()