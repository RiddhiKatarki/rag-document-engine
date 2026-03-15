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

![Architecture Diagram](image.png)

##  System Overview

The system consists of two pipelines:

1. **Document ingestion pipeline**  
   Uploaded documents are stored in Supabase Storage and processed by the ingestion pipeline. The pipeline extracts text, chunks documents, generates embeddings using SentenceTransformers, and stores them in a Postgres database using pgvector.

2. **Query pipeline**  
   User queries are embedded and passed to a retriever that performs vector similarity search in pgvector. The retrieved document chunks are then provided as context to the RedPill LLM to generate grounded responses.