from fastapi import APIRouter
from app.rag.rag_pipeline import answer_question

router = APIRouter()

@router.get("/ask")
def ask(question: str):

    answer = answer_question(question)

    return {"answer": answer}