from pydantic import BaseModel
from typing import List, Optional


class IngestRequest(BaseModel):
    paths: List[str]  # file paths under app/data/ or absolute


class QueryRequest(BaseModel):
    question: str
    k: Optional[int] = 5


class QueryResponse(BaseModel):
    answer: str
    context: List[str]