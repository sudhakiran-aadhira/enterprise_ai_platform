


from types import SimpleNamespace

from src.rag.rag_engine import RAGEngine


class FakeMongoCollection:

    def find_one(self, query):
        if query["tenant_id"] == 1:
            return {
                "chunk_id": "test-1",
                "tenant_id": 1,
                "source": "company_policy.txt",
                "content": "Employees receive 12 annual leave days."
            }

        return None


class FakeDatabase:

    def __getitem__(self, name):
        if name == "document_chunks":
            return FakeMongoCollection()

        raise KeyError(name)


class FakeMongoClient:

    def __init__(self, url):
        pass

    def __getitem__(self, name):
        if name == "enterprise_ai":
            return FakeDatabase()

        raise KeyError(name)

    def close(self):
        pass


class FakeQdrantClient:

    def __init__(self, url):
        pass

    def query_points(self, **kwargs):
        return SimpleNamespace(
            points=[
                SimpleNamespace(
                    payload={"chunk_id": "test-1"},
                    score=0.95
                )
            ]
        )

    def close(self):
        pass


def create_test_engine(monkeypatch):

    monkeypatch.setattr(
        "src.rag.rag_engine.MongoClient",
        FakeMongoClient
    )

    monkeypatch.setattr(
        "src.rag.rag_engine.QdrantClient",
        FakeQdrantClient
    )

    return RAGEngine()


def test_tenant_one_can_retrieve_document(monkeypatch):

    rag = create_test_engine(monkeypatch)

    result = rag.search("annual leave days", tenant_id=1)

    assert "12 annual leave days" in result["answer"]


def test_tenant_two_cannot_access_tenant_one_document(monkeypatch):

    rag = create_test_engine(monkeypatch)

    result = rag.search("annual leave days", tenant_id=2)

    assert result["sources"] == []
    assert "I don't know" in result["answer"]


def test_search_returns_source_information(monkeypatch):

    rag = create_test_engine(monkeypatch)

    result = rag.search("annual leave days", tenant_id=1)

    assert "company_policy.txt" in result["sources"]


def test_search_returns_similarity_score(monkeypatch):

    rag = create_test_engine(monkeypatch)

    result = rag.search("annual leave days", tenant_id=1)

    assert result["score"] == 0.95

