from openai import OpenAI

from app.config.settings import settings


class AnswerGenerator:
    def __init__(self):
        self.client = OpenAI(
            base_url=settings.llm_base_url,
            api_key="lm-studio",)
    def generate(self, query: str, contexts: list[dict]) -> str:
        context_text = "\n\n".join(
            context["text"]
            for context in contexts)
        prompt = f"""
        Ты — AI ассистент платформы Rubbles Customer Insight.
        Отвечай строго по предоставленному контексту.
        Не добавляй шаги, которых нет в контексте.
        Не объединяй разные сценарии из разных частей контекста, если вопрос спрашивает один конкретный сценарий.
        Если информации недостаточно — напиши: "В предоставленном контексте нет полной информации".
        Контекст:
        {context_text}
        Вопрос:
        {query}
        """
        response = self.client.chat.completions.create(
            model=settings.llm_model,
            temperature=0.2,
            messages=[
                {
                    "role": "system",
                    "content": "Ты эксперт по платформе Rubbles Customer Insight.",
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
        )

        return response.choices[0].message.content