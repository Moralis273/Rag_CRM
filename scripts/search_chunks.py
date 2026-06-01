from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
from app.config.settings import settings

query="Как создать сегмент клиентов с фильтром по связанным сущностям"
model=SentenceTransformer(settings.embedding_model)
client=QdrantClient(url=settings.qdrant_url)
query_vector=model.encode("query: "+query,normalize_embeddings=True).tolist()
results = client.query_points(
    collection_name=settings.qdrant_collection,
    query=query_vector,
    limit=5
).points
for i,result in enumerate(results,start=1):
    print("=" * 80)
    print(f"RESULT {i}")
    print(f"SCORE: {result.score}")
    print(f"SOURCE: {result.payload['source_file']}")
    print(result.payload["text"][:1000])