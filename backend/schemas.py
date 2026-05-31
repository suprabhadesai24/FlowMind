from typing import Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime

# Auth
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True

# Token
class Token(BaseModel):
    access_token: str
    token_type: str
    expires_in: int

class TokenData(BaseModel):
    username: Optional[str] = None

# Workflow
class WorkflowCreate(BaseModel):
    name: str
    description: Optional[str] = None

class WorkflowOut(BaseModel):
    id: int
    name: str
    description: Optional[str]

    class Config:
        orm_mode = True

# Document
class DocumentCreate(BaseModel):
    filename: str
    content_type: Optional[str]
    content: Optional[str]

class DocumentOut(BaseModel):
    id: int
    filename: str
    content_type: Optional[str]
    uploaded_at: datetime

    class Config:
        orm_mode = True