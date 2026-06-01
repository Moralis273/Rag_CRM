import json
import re
from pathlib import Path
from rank_bm25 import BM25Okapi

def tokenize(text: str) -> list[str]:
    text=text.lower()
    return re.findall(r"[a-zа-яё0-9_-]+", text)

class BM25Retriever():
    def __init__(self,chunk_path: str= "storage/chunks.json"):
        self.chunk_path=Path(chunk_path)
        with open(self.chunk_path,"r", encoding="utf-8") as f:
            self.chunks=json.load(f)
        self.tokenized_corpus=[tokenize(chunk["text"]) for chunk in self.chunks]
        self.bm25=BM25Okapi(self.tokenized_corpus)
    
    def search(self,query: str,top_k: int=20, doc_type: str | None=None) -> list[dict]:
        tokenize_query=tokenize(query)
        scores=self.bm25.get_scores(tokenize_query)
        results=[]
        for idx, score in enumerate(scores):
            chunk = self.chunks[idx]
            if doc_type is not None and chunk.get("doc_type") != doc_type:
                continue
            results.append(
                {   "score": float(score),
                    "bm25_score": float(score),
                    "chunk_id": chunk["chunk_id"],
                    "source_file": chunk["source_file"],
                    "doc_type": chunk.get("doc_type"),
                    "text": chunk["text"],  })
        results.sort(key=lambda x: x["bm25_score"],reverse=True,)
        print("\nBM25 TOP RESULTS")
        for result in results[:5]:
            print(
                result["bm25_score"],
                result["source_file"],
                result["chunk_id"])
        return results[:top_k]
