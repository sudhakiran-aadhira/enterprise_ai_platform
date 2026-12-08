

import os
import hashlib

from pymongo import MongoClient
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)


VECTOR_SIZE = 384
COLLECTION_NAME = "company_documents"


class RAGEngine:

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

        self.mongo_collection = (
            self.mongo_client["enterprise_ai"]["document_chunks"]
        )

        self.qdrant = QdrantClient(url=qdrant_url)

    def create_embedding(self, text):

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

    def search(self, question, tenant_id=1):

        query_vector = self.create_embedding(question)

        search_result = self.qdrant.query_points(
            collection_name=COLLECTION_NAME,
            query=query_vector,
            query_filter=Filter(
                must=[
                    FieldCondition(
                        key="tenant_id",
                        match=MatchValue(value=tenant_id)
                    )
                ]
            ),
            limit=5,
            with_payload=True
        )

        results = []

        for point in search_result.points:

            payload = point.payload or {}

            document = self.mongo_collection.find_one({
                "chunk_id": payload.get("chunk_id"),
                "tenant_id": tenant_id
            })

            if document:

                results.append({
                    "source": document["source"],
                    "content": document["content"],
                    "score": point.score
                })

        if not results:

            return {
                "answer": "I don't know based on the available documents.",
                "sources": []
            }

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return {
            "answer": results[0]["content"],
            "sources": list(set(
                item["source"] for item in results
            )),
            "score": results[0]["score"]
        }


