# app/db/session.py

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# per session
# In real projects, this comes from env vars
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./giftlist.db")

# For SQLite we need this connect_args; for Postgres you skip it
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()