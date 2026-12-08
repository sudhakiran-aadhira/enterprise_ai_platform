

class DocumentChunker:

    def __init__(self, chunk_size=500, overlap=50):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be greater than zero")
        if overlap < 0 or overlap >= chunk_size:
            raise ValueError("overlap must be smaller than chunk_size")

        self.chunk_size = chunk_size
        self.overlap = overlap

    def split_text(self, text):
        words = text.split()
        chunks = []
        start = 0

        while start < len(words):
            end = start + self.chunk_size
            chunk_words = words[start:end]

            if chunk_words:
                chunks.append(" ".join(chunk_words))

            if end >= len(words):
                break

            start = end - self.overlap

        return chunks