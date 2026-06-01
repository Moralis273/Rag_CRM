import json
from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
from sentence_transformers import SentenceTransformer

from app.config.settings import settings

#chunks_path=Path("storage/chunks.json")
chunks_path = Path("storage/chunks_with_images.json")
with open(chunks_path, "r", encoding="utf-8") as f:
    chunks=json.load(f)
    
print(f"Loaded chunks: {len(chunks)}")

model=SentenceTransformer(settings.embedding_model)
client=QdrantClient(url=settings.qdrant_url)

texts=["passage: "+chunk['text'] for chunk in chunks]
embeddings=model.encode(texts,normalize_embeddings=True,show_progress_bar=True)
points=[]

for idx,chunk in enumerate(chunks):
    points.append(PointStruct(
        id=idx,
        vector=embeddings[idx].tolist(),
        payload = {
            "text": chunk["text"],
            "source_file": chunk["source_file"],
            "chunk_id": chunk["chunk_id"],
            "doc_type": chunk.get("doc_type"),
            "section_title": chunk.get("section_title"),
            "section_h1": chunk.get("section_h1"),
            "section_h2": chunk.get("section_h2"),
            "section_h3": chunk.get("section_h3"),
            "paragraph_start": chunk.get("paragraph_start"),
            "paragraph_end": chunk.get("paragraph_end"),
            "images": chunk.get("images", []),
        }
    ))
client.upsert(collection_name=settings.qdrant_collection,points=points)
print("Indexed chunks into Qdrant")