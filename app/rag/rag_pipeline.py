from app.retrieval.retriever import Retriever
from app.llm.generator import AnswerGenerator
from app.retrieval.reranker import Reranker
from app.config.settings import settings
from app.retrieval.bm25_retriever import BM25Retriever
from app.query.transformer import QueryTransformer


class RAGPipeline:
    def __init__(self):
        self.retriever = Retriever()
        self.generator = AnswerGenerator()
        self.bm25_retriever = BM25Retriever()
        self.query_transformer = QueryTransformer()

        self.reranker = None
        if settings.reranker_provider != "disabled":
            self.reranker = Reranker()

    def _build_retrieval_queries(self, query: str, transformed: dict) -> list[str]:
        need_expansion = transformed.get("need_expansion", True)

        if not need_expansion:
            return [query]
        retrieval_queries = [query]

        rewritten_query = transformed.get("rewritten_query")
        if rewritten_query and rewritten_query not in retrieval_queries:
            retrieval_queries.append(rewritten_query)

        for variant in transformed.get("query_variants", []):
            if variant and variant not in retrieval_queries:
                retrieval_queries.append(variant)

        return retrieval_queries

    def _merge_contexts(
        self,
        dense_contexts: list[dict],
        bm25_contexts: list[dict],
        rrf_k: int = 60,
    ) -> list[dict]:
        merged = {}

        def add_contexts(contexts: list[dict], source_name: str):
            for rank, context in enumerate(contexts, start=1):
                key = (context["source_file"], context["chunk_id"])

                if key not in merged:
                    merged[key] = context.copy()
                    merged[key]["rrf_score"] = 0.0
                    merged[key]["retrieval_sources"] = []

                merged[key]["rrf_score"] += 1.0 / (rrf_k + rank)

                if source_name not in merged[key]["retrieval_sources"]:
                    merged[key]["retrieval_sources"].append(source_name)

                if source_name == "dense":
                    merged[key]["dense_score"] = context.get("score")

                if source_name == "bm25":
                    merged[key]["bm25_score"] = context.get("bm25_score")

        add_contexts(dense_contexts, "dense")
        add_contexts(bm25_contexts, "bm25")

        results = list(merged.values())
        results.sort(key=lambda x: x["rrf_score"], reverse=True)

        return results

    def ask(
        self,
        query: str,
        top_k: int = 2,
        doc_type: str | None = None,
    ) -> dict:
        transformed = self.query_transformer.transform(query)
        retrieval_queries = self._build_retrieval_queries(
            query=query,
            transformed=transformed,
        )

        print("\nQUERY TRANSFORMATION")
        print("Original:", query)
        print("Rewritten:", transformed.get("rewritten_query"))
        print("Variants:", transformed.get("query_variants"))
        print("Doc type hint:", transformed.get("doc_type_hint"))
        print("Retrieval queries:", retrieval_queries)

        candidate_k = settings.candidate_k

        all_dense_contexts = []
        all_bm25_contexts = []

        for retrieval_query in retrieval_queries:
            dense_contexts = self.retriever.query_points(
                query=retrieval_query,
                top_k=candidate_k,
                doc_type=doc_type,
            )

            bm25_contexts = self.bm25_retriever.search(
                query=retrieval_query,
                top_k=candidate_k,
                doc_type=doc_type,
            )

            all_dense_contexts.extend(dense_contexts)
            all_bm25_contexts.extend(bm25_contexts)

        contexts = self._merge_contexts(
            dense_contexts=all_dense_contexts,
            bm25_contexts=all_bm25_contexts,
        )

        print(f"Dense contexts: {len(all_dense_contexts)}")
        print(f"BM25 contexts: {len(all_bm25_contexts)}")
        print(f"Merged contexts: {len(contexts)}")

        if self.reranker is not None:
            contexts = self.reranker.rerank(
                query=query,
                documents=contexts,
                top_k=top_k,
            )
        else:
            contexts = contexts[:top_k]

        answer = self.generator.generate(
            query=query,
            contexts=contexts,
        )

        return {
            "query": query,
            "transformed_query": transformed,
            "retrieval_queries": retrieval_queries,
            "answer": answer,
            "sources": contexts,
        }