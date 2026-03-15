import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.rag.rag_pipeline import answer_question

question = input("Ask a question: ")

answer = answer_question(question)

print("\nAnswer:")
print(answer)