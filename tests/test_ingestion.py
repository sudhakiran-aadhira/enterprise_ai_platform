


from types import SimpleNamespace

from src.documents import ingestion


class FakeMongoCollection:
    def __init__(self):
        self.documents = []

    def update_one(self, query, update, upsert=False):
        self.documents.append(update["$set"])


class FakeMongoDatabase:
    def __init__(self):
        self.collection = FakeMongoCollection()

    def __getitem__(self, name):
        return self.collection


class FakeMongoClient:
    def __init__(self, url):
        self.database = FakeMongoDatabase()

    def __getitem__(self, name):
        return self.database

    def close(self):
        pass


class FakeQdrantClient:
    def __init__(self, url):
        self.points = []
        self.created = False

    def get_collections(self):
        return SimpleNamespace(collections=[])

    def create_collection(self, **kwargs):
        self.created = True

    def upsert(self, **kwargs):
        self.points.extend(kwargs["points"])

    def close(self):
        pass


def setup_ingestion(monkeypatch, tmp_path):
    monkeypatch.setattr(
        ingestion,
        "MongoClient",
        FakeMongoClient
    )
    monkeypatch.setattr(
        ingestion,
        "QdrantClient",
        FakeQdrantClient
    )
    monkeypatch.setattr(
        ingestion,
        "DOCUMENT_FOLDER",
        tmp_path
    )

    return ingestion.DocumentIngestion()


def test_collection_is_created(monkeypatch, tmp_path):
    obj = setup_ingestion(monkeypatch, tmp_path)

    assert obj.qdrant.created is True


def test_embedding_has_correct_size(monkeypatch, tmp_path):
    obj = setup_ingestion(monkeypatch, tmp_path)

    vector = obj._create_embedding("hello enterprise AI")

    assert len(vector) == 384
    assert sum(vector) == 3.0


def test_ingest_one_document(monkeypatch, tmp_path):
    obj = setup_ingestion(monkeypatch, tmp_path)

    file_path = tmp_path / "policy.txt"
    file_path.write_text(
        "Employees receive 12 annual leave days.",
        encoding="utf-8"
    )

    count = obj.ingest_documents(tenant_id=1)

    assert count == 1
    assert len(obj.mongo_collection.documents) == 1
    assert len(obj.qdrant.points) == 1


def test_ingest_empty_folder(monkeypatch, tmp_path):
    obj = setup_ingestion(monkeypatch, tmp_path)

    count = obj.ingest_documents(tenant_id=1)

    assert count == 0


def test_missing_document_folder(monkeypatch, tmp_path):
    obj = setup_ingestion(monkeypatch, tmp_path)

    missing_folder = tmp_path / "missing"
    monkeypatch.setattr(
        ingestion,
        "DOCUMENT_FOLDER",
        missing_folder
    )

    count = obj.ingest_documents(tenant_id=1)

    assert count == 0

