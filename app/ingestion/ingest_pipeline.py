from sentence_transformers import SentenceTransformer
from app.ingestion.chunker import chunk_text
from app.db.connection import get_connection
from app.config import settings
from app.ingestion.supabase_storage import download_document
from app.ingestion.document_loader import load_txt, load_pdf
import json


class IngestPipeline:

    def __init__(self):
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)

    def generate_embedding(self, text):
        return self.model.encode(text).tolist()

    def insert_chunk(self, chunk, metadata=None):

        conn = get_connection()
        cursor = conn.cursor()

        embedding = self.generate_embedding(chunk)

        cursor.execute(
            """
            INSERT INTO documents (content, metadata, embedding)
            VALUES (%s, %s, %s)
            """,
            (chunk, json.dumps(metadata), embedding)
        )

        conn.commit()

        cursor.close()
        conn.close()

    def ingest_document(self, text, metadata=None):

        chunks = chunk_text(
            text,
            chunk_size=settings.CHUNK_SIZE,
            overlap=settings.CHUNK_OVERLAP
        )

        print(f"Total chunks created: {len(chunks)}")

        for chunk in chunks:
            self.insert_chunk(chunk, metadata)

        print("Document ingestion complete.")


def ingest_from_storage(filename):

    file_bytes = download_document(filename)

    if filename.endswith(".txt"):
        text = load_txt(file_bytes)

    elif filename.endswith(".pdf"):
        text = load_pdf(file_bytes)

    else:
        raise ValueError("Unsupported file type")

    pipeline = IngestPipeline()

    pipeline.ingest_document(
        text,
        metadata={"source": filename}
    )