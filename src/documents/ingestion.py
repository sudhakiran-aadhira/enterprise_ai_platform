import os
import hashlib
import uuid
from pathlib import Path

from pymongo import MongoClient
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct
)

from src.documents.chunker import DocumentChunker


DOCUMENT_FOLDER = Path("data/documents")
COLLECTION_NAME = "company_documents"
VECTOR_SIZE = 384


class DocumentIngestion:

    def __init__(self):
        mongo_url = os.getenv(
            "MONGODB_URL",
            "mongodb://localhost:27017"
        )

        qdrant_url = os.getenv(
            "QDRANT_URL",
            "http://localhost:6333"
        )

        self.mongo_client = MongoClient(mongo_url)
        self.mongo_db = self.mongo_client["enterprise_ai"]
        self.mongo_collection = self.mongo_db["document_chunks"]

        self.qdrant = QdrantClient(url=qdrant_url)

        self.chunker = DocumentChunker(
            chunk_size=100,
            overlap=20
        )

        self._create_collection()

    def _create_collection(self):
        collections = [
            item.name
            for item in self.qdrant.get_collections().collections
        ]

        if COLLECTION_NAME not in collections:
            self.qdrant.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(
                    size=VECTOR_SIZE,
                    distance=Distance.COSINE
                )
            )

    def _create_embedding(self, text):
        vector = [0.0] * VECTOR_SIZE

        for word in text.lower().split():
            digest = hashlib.sha256(
                word.encode("utf-8")
            ).digest()

            index = int.from_bytes(
                digest[:4],
                byteorder="big"
            ) % VECTOR_SIZE

            vector[index] += 1.0

        return vector

    def ingest_documents(self, tenant_id=1):

        if not DOCUMENT_FOLDER.exists():
            print("Document folder not found.")
            return 0

        total_chunks = 0

        for file_path in DOCUMENT_FOLDER.glob("*.txt"):

            content = file_path.read_text(
                encoding="utf-8"
            )

            chunks = self.chunker.split_text(content)

            for index, chunk in enumerate(chunks):

                chunk_id = str(
                    uuid.uuid5(
                        uuid.NAMESPACE_URL,
                        f"{tenant_id}:{file_path.name}:{index}"
                    )
                )

                metadata = {
                    "chunk_id": chunk_id,
                    "tenant_id": tenant_id,
                    "source": file_path.name,
                    "content": chunk,
                    "chunk_index": index
                }

                self.mongo_collection.update_one(
                    {"chunk_id": chunk_id},
                    {"$set": metadata},
                    upsert=True
                )

                self.qdrant.upsert(
                    collection_name=COLLECTION_NAME,
                    points=[
                        PointStruct(
                            id=chunk_id,
                            vector=self._create_embedding(chunk),
                            payload=metadata
                        )
                    ]
                )

                total_chunks += 1

        return total_chunks


if __name__ == "__main__":

    ingestion = DocumentIngestion()

    count = ingestion.ingest_documents(tenant_id=1)

    print("Document ingestion completed.")
    print("Chunks processed:", count)

    ingestion.mongo_client.close()
    ingestion.qdrant.close()