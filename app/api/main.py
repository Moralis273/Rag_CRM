from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from app.rag.rag_pipeline import RAGPipeline

app=FastAPI(title="Rubbles RAG API")

rag_pipeline=RAGPipeline()

class AskRequest(BaseModel):
    query: str
    top_k: int=2
    doc_type: str | None=None
    
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(request: AskRequest):
    try:
        return rag_pipeline.ask(
            query=request.query,
            top_k=request.top_k,
            doc_type=request.doc_type,
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )

#uvicorn app.api.main:app --reload --port 8000