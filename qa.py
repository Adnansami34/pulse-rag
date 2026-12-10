"""Step 3: Retrieve relevant chunks and ask the LLM to answer with citations.
This version uses the Groq cloud API (no Ollama needed)."""
import os
from openai import OpenAI
from store import search

MODEL = "openai/gpt-oss-120b"  # a production model on Groq

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

SYSTEM_PROMPT = """You are a medical records assistant. Answer ONLY from the numbered sources.
Rules:
- Cite every fact with its source number, like [1] or [2][3].
- If the sources don't contain the answer, reply exactly:
  "I couldn't find this in the patient's records."
- Copy values, units and dates exactly as written in the sources.
- Do not diagnose or recommend treatment; report what the records say."""


def build_context(hits: list[dict]) -> str:
    return "\n\n".join(
        f"[{i}] ({h['doc_name']}, page {h['page']}, section: {h['section']})\n{h['text']}"
        for i, h in enumerate(hits, start=1)
    )


def answer(question: str, patient_id: str, k: int = 5) -> tuple[str, list[dict]]:
    if not os.environ.get("GROQ_API_KEY"):
        return "GROQ_API_KEY is not set. See the setup steps.", []
    hits = search(question, patient_id, k)
    if not hits:
        return "No records are indexed for this patient yet.", []
    prompt = f"Sources:\n{build_context(hits)}\n\nQuestion: {question}"
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0,
    )
    return response.choices[0].message.content, hits
