from sentence_transformers import CrossEncoder
from app.config.settings import settings

class Reranker:
    def __init__(self):
        self.model=CrossEncoder(settings.reranker_model)
        
    def rerank(self,query: str, documents: list[dict],top_k: int=3,) -> list[dict]:
        if not documents:
            return []
        pairs=[[query,doc['text']] for doc in documents]
        scores=self.model.predict(pairs)
        reranked=[]
        
        for doc, score in zip(documents, scores):
            new_doc = doc.copy()
            new_doc["rerank_score"] = float(score)
            reranked.append(new_doc)

        reranked.sort(
            key=lambda x: x["rerank_score"],
            reverse=True,
        )

        return reranked[:top_k]