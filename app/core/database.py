# app/core/database.py
import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, scoped_session
from contextlib import contextmanager

load_dotenv()

db_url = os.getenv("BASE_DB_URI")

if not db_url:
    raise Exception("BASE_DB_URI not found in .env")


engine = create_engine(
    db_url,
    pool_pre_ping=True,      # Detect dead connections
    pool_size=10,            # 10 active DB connections
    max_overflow=20,         # Extra 20 connections only when needed
    future=True,             # SQLAlchemy 2.0 mode
    connect_args={"check_same_thread": False} 
    if db_url.startswith("sqlite")
    else {}
)

SessionLocal = sessionmaker(
    autocommit=False, #  You must call .commit() manually
    autoflush=False, # Prevents SQLAlchemy from auto-writing unsaved models before queries.
    expire_on_commit=False, # Objects stay alive after commit
    bind=engine,
)

Base = declarative_base()

def get_db():
    db = SessionLocal()  # new session per request
    try:
        yield db          # give session to router / service
    finally:
        db.close()        # always close connection

# making a session manager 
@contextmanager
def db_session():
    session = SessionLocal()
    try:
        yield session        
        session.commit()
    except:
        session.rollback()
        raise
    finally:
        session.close()

