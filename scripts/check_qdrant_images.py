from qdrant_client import QdrantClient
from app.config.settings import settings

client = QdrantClient(url=settings.qdrant_url)

points, _ = client.scroll(
    collection_name=settings.qdrant_collection,
    limit=5,
    with_payload=True,
)

for point in points:
    payload = point.payload
    images = payload.get("images", [])

    print("=" * 80)
    print("chunk_id:", payload.get("chunk_id"))
    print("source:", payload.get("source_file"))
    print("images:", images)