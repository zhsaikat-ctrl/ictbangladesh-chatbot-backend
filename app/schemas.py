from pydantic import BaseModel
from typing import Optional, Dict, Any, List


class IngestItem(BaseModel):
content: str
metadata: Optional[Dict[str, Any]] = None


class ChatRequest(BaseModel):
message: str
session_id: Optional[str] = None


class ChatResponse(BaseModel):
mode: str
similarity: float
answer: str
sources: List[dict]