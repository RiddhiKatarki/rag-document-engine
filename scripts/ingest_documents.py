import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import os
from app.ingestion.ingest_pipeline import IngestPipeline


DATA_DIR = "data/documents"


def load_documents():

    documents = []

    for filename in os.listdir(DATA_DIR):

        path = os.path.join(DATA_DIR, filename)

        with open(path, "r", encoding="utf-8") as f:

            text = f.read()

            documents.append(
                {
                    "text": text,
                    "metadata": {"source": filename}
                }
            )

    return documents


def main():

    pipeline = IngestPipeline()

    documents = load_documents()

    for doc in documents:

        print(f"Ingesting: {doc['metadata']['source']}")

        pipeline.ingest_document(
            doc["text"],
            metadata=doc["metadata"]
        )


if __name__ == "__main__":

    main()