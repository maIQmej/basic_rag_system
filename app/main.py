from fastapi import FastAPI, HTTPException
from typing import List
from pathlib import Path

from app.models import IngestRequest, QueryRequest, QueryResponse
from app.utils import load_text_from_path, chunk_text
from app.rag import add_documents, retrieve, generate_answer
from app.settings import settings

app = FastAPI(title="Mini RAG Service", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/reset")
def reset_vector_store():
    from app.rag import reset_vector_store
    reset_vector_store()
    return {"status": "Vector store reset successfully"}

@app.post("/ingest")
def ingest(req: IngestRequest):
    texts: List[str] = []
    metas: List[dict] = []
    for raw in req.paths:
        try:
            text = load_text_from_path(raw)
            chunks = chunk_text(text)
            texts.extend(chunks)
            metas.extend({"source": raw, "chunk": i} for i in range(len(chunks)))
        except FileNotFoundError as e:
            raise HTTPException(status_code=404, detail=str(e))
    add_documents(texts, metas)
    return {"ingested_chunks": len(texts)}

@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest):
    hits = retrieve(req.question, k=req.k or settings.MAX_CONTEXT_DOCS)
    contexts = [c for c, _ in hits]
    if not contexts:
        raise HTTPException(status_code=404, detail="No context found. Ingest documents first.")
    answer = generate_answer(req.question, contexts)
    return QueryResponse(answer=answer, context=contexts)