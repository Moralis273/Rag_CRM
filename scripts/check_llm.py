from openai import OpenAI
from app.config.settings import settings

client=OpenAI(base_url=settings.llm_base_url,
              api_key="lm-studio")
response=client.chat.completions.create(
    model=settings.llm_model,
    messages=[{
        "role": "user",
        "content": "Ответь коротко: Что такое RAG"
    }],
    temperature=0.2,
)

print(response.choices[0].message.content)