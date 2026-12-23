from pathlib import Path

import chromadb

class ChromaVectorStore:
    def __init__(self, persist_directory: str):
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(
            parents=True,
            exist_ok = True
        )

        self.client = chromadb.PersistentClient(
            path= str(self.persist_directory)
        )

        self.collection = self.client.get_or_create_collection(
            name = "distributed_software_system",
            metadata = {"hnsw:space" : "cosine"}
        )
    def add_documents(self, chunks: list[dict], embeddings):
        if not chunks:
            raise ValueError("No chunks provided")
        if len(chunks) != len(embeddings):
            raise ValueError("Then Numbers of chunks and embeddings must match")

        ids = [f"chunk_{i} " for i in range(len(chunks))]
        documents = [ chunk["text"] for chunk in chunks]
        metadatas = [chunk['metadata'] for chunk in chunks]


        self.collection.upsert(
            ids = ids,
            documents= documents,
            embeddings= embeddings.tolist(),
            metadatas= metadatas
        )
        print("Document successfully stored")


    def get_collection_count(self):
        return self.collection.count()

    def search(self, query_embedding, n_results: int=3):
        total_records = self.collection.count()

        if total_records == 0:
            raise ValueError("The vector database is empty")

        n_results = min(n_results, total_records)
        results = self.collection.query(
            query_embeddings = [
                query_embedding.tolist()
            ],
            n_results = n_results,
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )
        return results