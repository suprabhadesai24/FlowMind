from typing import Generator
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
import os

from .database import SessionLocal

def get_db() -> Generator[Session, None, None]:
    if SessionLocal is None:
        raise RuntimeError("DATABASE_URL is not configured. Set DATABASE_URL environment variable before running.")
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()