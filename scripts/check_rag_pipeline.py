from app.rag.rag_pipeline import RAGPipeline


rag = RAGPipeline()
result = rag.ask(
    query="Как создать сегмент с фильтром по связанным сущностям?",
    top_k=2,)

print("\nQUESTION:")
print(result["query"])
print("\nANSWER:")
print(result["answer"])
print("\nSOURCES:")
for i, source in enumerate(result["sources"], start=1):
    print(
        f"{i}. score={source['score']:.4f}, "
        f"source={source['source_file']}, "
        f"chunk_id={source['chunk_id']}")