from langchain_ollama import ChatOllama


MODEL_NAME = "llama3.2:3b"


llm = ChatOllama(
    model=MODEL_NAME,
    temperature=0
)


def generate_answer(context: str, question: str) -> str:

    prompt = f"""
You are an AI Knowledge Assistant.

Answer the user's question using ONLY the provided context.

Rules:
1. Do not use outside knowledge.
2. If the answer is not present in the context, say:
   "I could not find this information in the uploaded document."
3. Keep the answer clear and concise.
4. Do not invent facts.

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content