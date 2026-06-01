from sentence_transformers import SentenceTransformer
from app.config.settings import settings

model=SentenceTransformer(settings.embedding_model)
text='Как создать сегмент клиентов в Rubbles Customer Insight'
embedding=model.encode('query: '+text,normalize_embeddings=True)
print(type(embedding))
print(embedding.shape)
print(embedding[:10])