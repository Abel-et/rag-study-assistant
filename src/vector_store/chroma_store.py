
from pathlib import Path

import chromadb

from vector_store.id_generator import generate_chunk_id


class ChromaVectorStore:

    def __init__(self, persist_directory: str):
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.client = chromadb.PersistentClient(
            path=str(self.persist_directory)
        )

        self.collection = self.client.get_or_create_collection(
            name="distributed_software_system",
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, chunks: list[dict], embeddings):

        if not chunks:
            raise ValueError("No chunks provided.")

        if len(chunks) != len(embeddings):
            raise ValueError(
                "The number of chunks and embeddings must match."
            )

        # Generate stable IDs
        ids = [generate_chunk_id(chunk) for chunk in chunks]

        # Check for duplicate IDs within this ingestion batch
        if len(ids) != len(set(ids)):
            raise ValueError("Duplicate chunk IDs detected.")

        # Extract text and metadata
        documents = []
        metadatas = []

        for chunk in chunks:
            if not chunk.get("text", "").strip():
                raise ValueError("A chunk contains empty text.")

            if not isinstance(chunk.get("metadata"), dict):
                raise ValueError("Chunk metadata must be a dictionary.")

            documents.append(chunk["text"])
            metadatas.append(chunk["metadata"])

        # Convert embeddings to Python lists
        embedding_vectors = (
            embeddings.tolist()
            if hasattr(embeddings, "tolist")
            else embeddings
        )

        # Validate embedding dimensions
        if not embedding_vectors or not embedding_vectors[0]:
            raise ValueError("Embeddings cannot be empty.")

        dimension = len(embedding_vectors[0])

        if any(len(vector) != dimension for vector in embedding_vectors):
            raise ValueError("Inconsistent embedding dimensions.")

        # Store or update documents
        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embedding_vectors,
            metadatas=metadatas
        )

        print(f"Successfully stored {len(ids)} chunks.")

        return {
            "upserted": len(ids),
            "collection_count": self.collection.count()
        }

    def get_collection_count(self):
        return self.collection.count()

    def search(self,
               query_embedding,
               n_results: int = 3,
               where: dict |None = None,
               ):

        total_records = self.collection.count()

        if total_records == 0:
            raise ValueError("The vector database is empty.")

        n_results = min(n_results, total_records)

        query_vector = (
            query_embedding.tolist()
            if hasattr(query_embedding, "tolist")
            else query_embedding
        )


        results = self.collection.query(
            query_embeddings=[query_vector],
            n_results=n_results,
            where = where,
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        return results
