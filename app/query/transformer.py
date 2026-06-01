import json

from openai import OpenAI

from app.config.settings import settings


class QueryTransformer:

    def __init__(self):
        self.client = OpenAI(
            base_url=settings.llm_base_url,
            api_key="lm-studio",
        )

    def transform(self, query: str) -> dict:
        prompt = f"""
Ты улучшаешь поисковые запросы для RAG-системы по документации платформы Rubbles Customer Insight.

Важно:
- Речь всегда идет о платформе Rubbles Customer Insight.
- Слова "сущность", "сегмент", "кампания", "процесс", "узел", "фильтр" относятся к интерфейсу и документации Rubbles Customer Insight.
- Не интерпретируй вопрос как вопрос про RAG, ML, программирование или общую теорию, если пользователь явно этого не сказал.

Пользовательский вопрос:
{query}

Верни JSON следующего вида:

{{
  "need_expansion": true,
  "rewritten_query": "...",
  "query_variants": [
    "...",
    "...",
    "..."
  ],
  "doc_type_hint": "use_case|user_guide|null"
}}

Правила:

1. rewritten_query должен быть более подробным и понятным для поиска.

2. query_variants должны содержать разные формулировки вопроса.

3. Если вопрос начинается с:
- "как", "каким образом", "создать", "настроить"
то doc_type_hint = "use_case"

4. Если вопрос начинается с:
- "что такое", "что означает", "как работает"
то doc_type_hint = "user_guide"

5. Верни только JSON.
"""

        response = self.client.chat.completions.create(
            model=settings.llm_model,
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": "Ты эксперт по поисковым системам и документации.",
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
        )

        content = response.choices[0].message.content

        return self._parse_json_response(content)

    def _parse_json_response(self, content: str) -> dict:
        content = content.strip()

        if content.startswith("```"):
            content = content.replace("```json", "").replace("```", "").strip()

        start = content.find("{")
        end = content.rfind("}")

        if start == -1 or end == -1:
            raise ValueError(f"LLM did not return JSON: {content}")

        json_text = content[start:end + 1]

        return json.loads(json_text)