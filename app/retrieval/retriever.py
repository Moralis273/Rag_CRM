from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
from app.config.settings import settings
from qdrant_client.models import Filter,FieldCondition,MatchValue

class Retriever:
    def __init__(self):
        self.embedding_model=SentenceTransformer(settings.embedding_model)
        self.qdrant_client=QdrantClient(url=settings.qdrant_url)
        
    def query_points(self,
                     query: str, 
                     top_k: int=2,
                     doc_type: str | None=None) -> list[dict]:
        query_vector=self.embedding_model.encode("query: " + query,normalize_embeddings=True).tolist()
        
        query_filter=None
        if doc_type is not None:
            query_filter=Filter(
                must=[FieldCondition(
                    key='doc_type',
                    match=MatchValue(value=doc_type)
                )]
            )
        
        results=self.qdrant_client.query_points(collection_name=settings.qdrant_collection,
                                          query=query_vector,
                                          query_filter=query_filter,
                                          limit=top_k).points
        return [
            {
                "score": result.score,
                "section_title": result.payload.get("section_title"),
                "section_h1": result.payload.get("section_h1"),
                "section_h2": result.payload.get("section_h2"),
                "section_h3": result.payload.get("section_h3"),
                "chunk_id": result.payload["chunk_id"],
                "source_file": result.payload["source_file"],
                "doc_type": result.payload.get("doc_type"),
                "section_title": result.payload.get("section_title"),
                "paragraph_start": result.payload.get("paragraph_start"),
                "paragraph_end": result.payload.get("paragraph_end"),
                "images": result.payload.get("images", []),
                "text": result.payload["text"],
            }
            for result in results
        ]
        