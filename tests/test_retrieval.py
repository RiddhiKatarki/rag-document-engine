import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.retrieval.vector_search import search
from app.embeddings.embedding_model import embed

query = "What is FastAPI?"

embedding = embed(query)

results = search(embedding)

for r in results:
    print(r)