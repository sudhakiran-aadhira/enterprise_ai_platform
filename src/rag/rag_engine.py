
from pathlib import Path


DOCUMENT_FOLDER = Path("data/documents")


class RAGEngine:

    def __init__(self):
        self.documents = []

    def load_documents(self):

        self.documents = []

        for file_path in DOCUMENT_FOLDER.glob("*.txt"):

            content = file_path.read_text(encoding="utf-8")

            self.documents.append({
                "source": file_path.name,
                "content": content
            })

        return len(self.documents)

    def search(self, question):

        if not self.documents:
            self.load_documents()

        question_words = set(question.lower().split())

        results = []

        for document in self.documents:

            content = document["content"]
            sentences = content.split("\n")

            for sentence in sentences:

                if not sentence.strip():
                    continue

                sentence_words = set(sentence.lower().split())

                score = len(question_words.intersection(sentence_words))

                if score > 0:
                    results.append({
                        "source": document["source"],
                        "content": sentence.strip(),
                        "score": score
                    })

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        if not results:
            return {
                "answer": "I don't know based on the available documents.",
                "sources": []
            }

        return {
            "answer": results[0]["content"],
            "sources": list(set(
                item["source"] for item in results
            ))
        }


if __name__ == "__main__":

    rag = RAGEngine()

    count = rag.load_documents()

    print("Documents loaded:", count)

    print("\nQUESTION:")
    question = "How many annual leave days are available?"

    print(question)

    print("\nANSWER:")
    print(rag.search(question))

