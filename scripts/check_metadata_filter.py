from app.retrieval.retriever import Retriever

retriever = Retriever()

query = "Как создать сегмент с фильтром по связанным сущностям?"

for doc_type in [None, "use_case", "user_guide"]:
    print("=" * 80)
    print("DOC_TYPE:", doc_type)

    results = retriever.query_points(
        query=query,
        top_k=3,
        doc_type=doc_type,
    )

    for r in results:
        print(
            r["score"],
            r["doc_type"],
            r["source_file"],
            r["chunk_id"],
        )