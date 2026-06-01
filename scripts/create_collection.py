from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams,Distance

from app.config.settings import settings

client=QdrantClient(url=settings.qdrant_url)
client.recreate_collection(collection_name=settings.qdrant_collection,
                           vectors_config=VectorParams(size=1024,distance=Distance.COSINE),)

print("Collection created")