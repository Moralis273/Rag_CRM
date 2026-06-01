from app.rag.rag_pipeline import RAGPipeline

query = "Как создать сегмент с фильтром по связанным сущностям?"

rag = RAGPipeline()

result = rag.ask(
    query=query,
    top_k=3,
)

print("\nQUESTION:")
print(result["query"])

print("\nANSWER:")
print(result["answer"])

print("\nSOURCES:")
for i, source in enumerate(result["sources"], start=1):
    print(
        f"{i}. "
        f"dense_score={source.get('dense_score')}, "
        f"bm25_score={source.get('bm25_score')}, "
        f"rrf_score={source.get('rrf_score')}, "
        f"rerank_score={source.get('rerank_score')}, "
        f"retrieval_sources={source.get('retrieval_sources')}, "
        f"file={source.get('source_file')}, "
        f"doc_type={source.get('doc_type')}, "
        f"chunk_id={source.get('chunk_id')}"
    )