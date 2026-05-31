from os import getenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Read DATABASE_URL from the environment. Do not assume or hardcode values here.
DATABASE_URL = getenv("DATABASE_URL", "sqlite:///flowedge.db")

# Create engine, session factory and Base declarative class
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
