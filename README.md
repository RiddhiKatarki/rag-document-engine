# RAG Document Engine

A Retrieval-Augmented Generation system that allows users to upload documents and ask questions.

## Features

- Upload PDF and TXT documents
- Automatic chunking and embeddings
- Vector search using pgvector
- LLM-powered answers
- Supabase storage
- Streamlit UI

## Run locally

pip install -r requirements.txt

streamlit run ui/streamlit_app.py