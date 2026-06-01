import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv() 
@dataclass
class Settings:
    app_env: str = os.getenv("APP_ENV", "local")

    qdrant_url: str = os.getenv("QDRANT_URL", "http://localhost:6333")
    qdrant_collection: str = os.getenv("QDRANT_COLLECTION", "rubbles_docs")

    embedding_provider: str = os.getenv("EMBEDDING_PROVIDER", "local")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-large")

    reranker_provider: str = os.getenv("RERANKER_PROVIDER", "disabled")
    reranker_model: str = os.getenv("RERANKER_MODEL", "BAAI/bge-reranker-v2-m3")

    llm_provider: str = os.getenv("LLM_PROVIDER", "local")
    llm_base_url: str = os.getenv("LLM_BASE_URL", "http://localhost:1234/v1")
    llm_model: str = os.getenv("LLM_MODEL", "local-model")

    top_k: int = int(os.getenv("TOP_K", "2"))
    candidate_k: int = int(os.getenv("CANDIDATE_K", "20"))

settings = Settings()