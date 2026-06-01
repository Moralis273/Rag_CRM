def chunk_paragraphs(
    paragraphs: list[dict],
    chunk_size_words: int = 250,
    overlap_words: int = 30,
) -> list[dict]:

    chunks = []

    current_texts = []
    current_paragraph_indices = []
    current_words_count = 0

    current_metadata = None

    chunk_id = 0

    for paragraph in paragraphs:
        text = paragraph["text"]
        paragraph_index = paragraph["paragraph_index"]
        text_words_count = len(text.split())

        if current_metadata is None:
            current_metadata = paragraph

        if current_words_count + text_words_count > chunk_size_words and current_texts:
            chunk_text = "\n".join(current_texts)

            chunks.append(
                {
                    "chunk_id": chunk_id,
                    "text": chunk_text,
                    "source_file": current_metadata["source_file"],
                    "paragraph_start": min(current_paragraph_indices),
                    "paragraph_end": max(current_paragraph_indices),
                    "section_title": current_metadata.get("section_title"),
                    "section_h1": current_metadata.get("section_h1"),
                    "section_h2": current_metadata.get("section_h2"),
                    "section_h3": current_metadata.get("section_h3"),
                }
            )

            words = chunk_text.split()
            overlap_text = " ".join(words[-overlap_words:])

            current_texts = [overlap_text, text]
            current_paragraph_indices = [paragraph_index]
            current_words_count = len(overlap_text.split()) + text_words_count
            current_metadata = paragraph

            chunk_id += 1

        else:
            current_texts.append(text)
            current_paragraph_indices.append(paragraph_index)
            current_words_count += text_words_count

    if current_texts and current_metadata is not None:
        chunks.append(
            {
                "chunk_id": chunk_id,
                "text": "\n".join(current_texts),
                "source_file": current_metadata["source_file"],
                "paragraph_start": min(current_paragraph_indices),
                "paragraph_end": max(current_paragraph_indices),
                "section_title": current_metadata.get("section_title"),
                "section_h1": current_metadata.get("section_h1"),
                "section_h2": current_metadata.get("section_h2"),
                "section_h3": current_metadata.get("section_h3"),
            }
        )

    return chunks