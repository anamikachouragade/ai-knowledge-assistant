from services.llm_service import generate_answer


context = """
Retrieval Augmented Generation (RAG) combines
information retrieval with language generation.
A retriever finds relevant information from a
knowledge base and provides it to a language model
as context.
"""

question =  "Who invented RAG?"

answer = generate_answer(context, question)

print("\nANSWER:")
print(answer)