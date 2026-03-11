from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

def get_engine(db_url: str = "sqlite:///books.db"):
    return create_engine(
        db_url,
        connect_args={"check_same_thread": False}
        if db_url.startswith("sqlite")
        else {},
    )

def get_session_factory(engine):
    return sessionmaker(bind=engine, autoflush=False, autocommit=False)
