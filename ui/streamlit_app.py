import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import streamlit as st
from app.ingestion.supabase_storage import upload_document
from app.ingestion.ingest_pipeline import ingest_from_storage
from app.rag.rag_pipeline import answer_question

st.title("📄 RAG Document Assistant")

st.subheader("Upload Document")

uploaded_file = st.file_uploader(
    "Upload document",
    type=["txt", "pdf"]
)

if uploaded_file:

    file_bytes = uploaded_file.getvalue()

    filename = uploaded_file.name

    upload_document(file_bytes, filename)

    ingest_from_storage(filename)

    st.success("Document uploaded and ingested")


st.divider()

st.subheader("Ask Questions")

query = st.text_input("Enter your question")

if query:

    answer = answer_question(query)

    st.write("### Answer")

    st.write(answer)