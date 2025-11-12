from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()


# ==========================
# Database Table Definition
# ==========================
class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)
    role = Column(String)
    content = Column(Text)


# ==========================
# Pydantic Models (Schemas)
# ==========================
class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    mode: str
    similarity: float
    answer: str
    sources: Optional[List[dict]] = []


# ==========================
# Example Utility Function
# ==========================
def run_sample_ddl():
    DDL = [
        "CREATE TABLE IF NOT EXISTS messages (id SERIAL PRIMARY KEY, session_id TEXT, role TEXT, content TEXT);"
    ]

    for stmt in DDL:
        print("Running:", stmt)
