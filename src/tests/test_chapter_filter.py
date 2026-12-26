
from pathlib import Path

from embeddings.embedding_generator import EmbeddingGenerator
from vector_store.chroma_store import ChromaVectorStore

PROJECT_ROOT = Path(__file__).resolve().parents[2]


vector_store = ChromaVectorStore(
    persist_directory=str(PROJECT_ROOT/'chroma_db')
)

embedding_generator = EmbeddingGenerator()

question = "What is synchronization in distributed systems?"

query_embedding = embedding_generator.generate_embeddings(
    [question]
)[0]
results = vector_store.search(
    query_embedding= query_embedding,
    n_results=10,
    where ={
        'source': 'DS CH5 - SYNCHRONIZATION.ppt'
    }
)

print("\n========== CHAPTER 5 RETRIEVAL ==========\n")

for index, (document, metadata, distance) in enumerate(
    zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ),
    start=1
):
    print(f"\nResult {index}")
    print("Source:", metadata["source"])
    print("Slide:", metadata.get("slide"))
    print("Distance:", distance)
    print("Content:", document[:300])

