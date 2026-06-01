import os
import requests
import streamlit as st
from pathlib import Path


API_URL = os.getenv("API_URL", "http://api:8000")

st.set_page_config(
    page_title="Rubbles RAG Assistant",
    layout="wide",
)

st.title("Rubbles RAG Assistant")

query = st.text_area(
    "Введите вопрос по Rubbles Customer Insight",
    height=120,
)

top_k = st.slider(
    "Количество фрагментов для ответа",
    min_value=1,
    max_value=5,
    value=2,
)

candidate_k = st.slider(
    "Количество кандидатов для поиска",
    min_value=5,
    max_value=50,
    value=20,
)

doc_type_label = st.selectbox(
    "Где искать",
    ["Все документы", "Use Cases", "User Guide"],
)

doc_type_map = {
    "Все документы": None,
    "Use Cases": "use_case",
    "User Guide": "user_guide",
}

doc_type = doc_type_map[doc_type_label]

if st.button("Спросить"):
    if not query.strip():
        st.warning("Введите вопрос.")
    else:
        try:
            with st.spinner("Ищу ответ в документации..."):
                response = requests.post(
                    f"{API_URL}/ask",
                    json={
                        "query": query,
                        "top_k": top_k,
                        "candidate_k": candidate_k,
                        "doc_type": doc_type,
                    },
                    timeout=120,
                )

            if response.status_code != 200:
                st.error(f"Ошибка API: {response.status_code}")
                st.text(response.text)

            else:
                result = response.json()

                st.subheader("Ответ")
                st.write(result.get("answer", "Ответ не найден."))

                st.subheader("Источники")

                sources = result.get("sources", [])

                if not sources:
                    st.info("Источники не вернулись от API.")

                else:
                    for source in sources:

                        dense_score = source.get("dense_score")
                        bm25_score = source.get("bm25_score")
                        rrf_score = source.get("rrf_score")
                        rerank_score = source.get("rerank_score")
                        retrieval_sources = source.get("retrieval_sources")

                        rerank_label = (
                            f"{rerank_score:.4f}"
                            if rerank_score is not None
                            else "None"
                        )

                        section_title = source.get("section_title")

                        title = (
                            f"{source.get('source_file')} | "
                            f"section={section_title} | "
                            f"doc_type={source.get('doc_type')} | "
                            f"chunk_id={source.get('chunk_id')} | "
                            f"retrieval={retrieval_sources} | "
                            f"rerank={rerank_label}"
                        )

                        with st.expander(title):

                            st.write("Dense score:", dense_score)
                            st.write("BM25 score:", bm25_score)
                            st.write("RRF score:", rrf_score)
                            st.write("Rerank score:", rerank_score)
                            st.write("Retrieval sources:", retrieval_sources)

                            st.markdown("---")

                            st.markdown("### Текст чанка")
                            st.write(source.get("text", ""))

                            images = source.get("images", [])

                            if images:
                                st.markdown("### Связанные изображения")

                                for image in images:
                                    raw_path = image.get("image_path", "")
                                    image_path = Path(raw_path.replace("\\", "/"))

                                    if image_path.exists():
                                        st.image(
                                            str(image_path),
                                            caption=(
                                                f"{image.get('image_id')} | "
                                                f"{image.get('width')}x{image.get('height')}"
                                            ),
                                            use_container_width=True,
                                        )
                                    else:
                                        st.warning(
                                            f"Изображение не найдено: {image_path}"
                                        )

        except requests.exceptions.RequestException as e:
            st.error("Не удалось обратиться к API.")
            st.exception(e)