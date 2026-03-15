from app.embeddings.embedding_model import embed
from app.retrieval.vector_search import search
from app.llm.redpill_client import generate


def answer_question(question):

    query_embedding = embed(question)

    context_docs = search(query_embedding)

    context = "\n".join(context_docs)

    prompt = f"""
Answer the question using ONLY the provided context.

Context:
{context}

Question:
{question}
"""

    return generate(prompt)