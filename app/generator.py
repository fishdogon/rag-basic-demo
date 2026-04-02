from openai import OpenAI
from app.config import OPENAI_API_KEY, OPENAI_BASE_URL, OPENAI_MODEL
import re

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL
)

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    text = re.sub(r"^```json\s*", "", text.strip(), flags=re.I)
    text = re.sub(r"^```\s*", "", text.strip())
    text = re.sub(r"\s*```$", "", text.strip())
    return text.strip()

def generate_answer(query: str, retrieved_chunks: list[dict]) -> str:
    context = "\n\n".join(
        [f"[来源: {chunk['source']}]\n{chunk['content']}" for chunk in retrieved_chunks]
    )

    system_prompt = (
        "你是一个知识库问答助手。"
        "请严格基于给定的检索内容回答问题。"
        "如果检索内容不足以回答，就明确说不知道，不要编造。"
        "回答尽量简洁，并优先引用检索到的信息。"
    )

    user_prompt = f"用户问题：{query}\n\n检索内容：\n{context}"

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
    )

    return clean_text(response.choices[0].message.content)