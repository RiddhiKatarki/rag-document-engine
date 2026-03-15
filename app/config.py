import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """
    Central configuration for the RAG application.
    Values are read from environment variables.
    """

    # -----------------------------
    # Database (Supabase / pgvector)
    # -----------------------------
    DB_HOST = os.getenv("DB_HOST")
    DB_NAME = os.getenv("DB_NAME", "postgres")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_PORT = int(os.getenv("DB_PORT", 5432))

    # -----------------------------
    # Embedding Model
    # -----------------------------
    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # -----------------------------
    # Chunking Parameters
    # -----------------------------
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 50))

    # -----------------------------
    # Vector Search
    # -----------------------------
    TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", 3))

    # -----------------------------
    # LLM (RedPill API)
    # -----------------------------
    REDPILL_API_KEY = os.getenv("REDPILL_API_KEY")
    REDPILL_BASE_URL = os.getenv(
        "REDPILL_BASE_URL",
        "https://api.redpill.ai/v1"
    )
    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")


    # Supabase storage
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY")
    SUPABASE_BUCKET = os.getenv("SUPABASE_BUCKET", "documents")

settings = Settings()