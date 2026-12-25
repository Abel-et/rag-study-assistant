from pathlib import Path

from embeddings.embedding_generator import EmbeddingGenerator
from vector_store.chroma_store import ChromaVectorStore

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CHROMA_PATH = PROJECT_ROOT / "chroma_db"


def test_course_retrieval():
    print("============ Course Retrieval Test ============")

    vector_store = ChromaVectorStore(
        persist_directory=str(CHROMA_PATH)
    )

    total_records = vector_store.get_collection_count()
    print(f"\nTotal records in ChromaDB: {total_records}")
    question = input("Enter your question here :  ")

    embedding_generator = EmbeddingGenerator()
    querry_embedding = embedding_generator.generate_embeddings(
        [question]
    )[0]
    print('Query embedding generated. ')
    results = vector_store.search(
        query_embedding=querry_embedding,
        n_results=5
    )
    # 5. Display retrieved results
    print("\n========== RETRIEVED RESULTS ==========")

    for index, (document, metadata, distance) in enumerate(
            zip(
                results["documents"][0],
                results["metadatas"][0],
                results["distances"][0]
            ),
            start=1
    ):
        print(f"\nResult {index}")
        print(f"Source: {metadata.get('source')}")
        print(f"File type: {metadata.get('file_type')}")
        print(f"Page/Slide: {metadata.get('page', metadata.get('slide'))}")
        print(f"Chunk index: {metadata.get('chunk_index')}")
        print(f"Distance: {distance}")
        print(f"Content:\n{document[:500]}")

    print("\n========== RETRIEVAL TEST COMPLETED ==========")


if __name__ == "__main__":
    test_course_retrieval()
