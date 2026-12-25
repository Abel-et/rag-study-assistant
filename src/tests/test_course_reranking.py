from pathlib import Path

from embeddings.embedding_generator import EmbeddingGenerator
from vector_store.chroma_store import  ChromaVectorStore
from retrieval.reranker import Reranker


PROJECT_ROOT = Path(__file__).resolve().parents[2]

CHROMA_PATH = PROJECT_ROOT / "chroma_db"

def test_course_reranking():
    print("============course reranking test =============")


    vector_store = ChromaVectorStore(
        persist_directory=str(CHROMA_PATH)
    )

    print(f"\n Total records : {vector_store.get_collection_count()}")
    question = input("\n Enter your question: ").strip()

    if not question:
        raise  ValueError("Question not provided")

    embedding_generator = EmbeddingGenerator()
    query_embedding = embedding_generator.generate_embeddings(
        [question],
    )[0]
    search_results = vector_store.search(
        query_embedding=query_embedding,
        n_results=10
    )

    print("\n========== ORIGINAL RETRIEVAL RESULTS ==========")

    for index, (document, metadata, distance) in enumerate(
            zip(
                search_results["documents"][0],
                search_results["metadatas"][0],
                search_results["distances"][0]
            ),
            start=1
    ):
        print(f"\nResult {index}")
        print(f"Source: {metadata.get('source')}")
        print(f"Page/Slide: {metadata.get('page', metadata.get('slide'))}")
        print(f"Vector distance: {distance:.4f}")
        print(f"Content: {document[:300]}")

    # 5. Initialize reranker
    reranker = Reranker()

    # 6. Rerank retrieved candidates
    reranked_results = reranker.rerank(
        query=question,
        search_results=search_results,
        top_k=10
    )

    # 7. Display reranked results
    print("\n========== RERANKED TOP 10 RESULTS ==========")

    for index, result in enumerate(reranked_results, start=1):
        metadata = result["metadata"]

        print(f"\nResult {index}")
        print(f"Source: {metadata.get('source')}")
        print(f"Page/Slide: {metadata.get('page', metadata.get('slide'))}")
        print(f"Vector distance: {result['vector_distance']:.4f}")
        print(f"Rerank score: {result['rerank_score']:.4f}")
        print(f"Content: {result['document'][:500]}")

    print("\n========== RERANKING TEST COMPLETED ==========")


if __name__ == "__main__":
    test_course_reranking()
