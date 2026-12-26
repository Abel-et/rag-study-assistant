
from pathlib import Path
import sys

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SRC_PATH = PROJECT_ROOT / "src"

sys.path.insert(0, str(SRC_PATH))

from embeddings.embedding_generator import EmbeddingGenerator
from vector_store.chroma_store import ChromaVectorStore
from retrieval.reranker import Reranker


# Evaluation questions and their expected relevant sources
EVALUATION_DATASET = [
    {
        "question": "What is transparency in distributed systems?",
        "relevant_sources": [
            {"source": "DS CH1 Intro to DS.pptx", "location": 16},
            {"source": "distributed_chapter_1.pdf", "location": 15},
        ],
    },
    {
        "question": "Explain the difference between migration transparency and relocation transparency.",
        "relevant_sources": [
            {"source": "DS CH1 Intro to DS.pptx", "location": 17},
            {"source": "distributed_chapter_1.pdf", "location": 16},
        ],
    },
    {
        "question": "Why do processes synchronize in distributed systems?",
        "relevant_sources": [
            {"source": "DS CH5 - SYNCHRONIZATION.ppt", "location": 5},
            {"source": "DS CH5 - SYNCHRONIZATION.ppt", "location": 6},
        ],
    },
    {
        "question": "Why is synchronization important in distributed systems?",
        "relevant_sources": [
            {"source": "DS CH5 - SYNCHRONIZATION.ppt", "location": 5},
            {"source": "DS CH5 - SYNCHRONIZATION.ppt", "location": 6},
        ],
    },
    {
        "question": "What is clock synchronization?",
        "relevant_sources": [
            {"source": "DS CH5 - SYNCHRONIZATION.ppt", "location": 7},
        ],
    },
]


def is_relevant(metadata: dict, relevant_sources: list[dict]) -> bool:
    """
    Check whether a retrieved chunk matches one of
    the expected source locations.
    """

    source = metadata.get("source")

    # PDF documents use page; PowerPoint documents use slide
    location = metadata.get("page", metadata.get("slide"))

    for expected in relevant_sources:
        if (
            source == expected["source"]
            and location == expected["location"]
        ):
            return True

    return False


def reciprocal_rank(results: list[dict], relevant_sources: list[dict]) -> float:
    """
    Calculate reciprocal rank.

    If the first relevant result is at position 1:
        RR = 1 / 1 = 1.0

    If it is at position 3:
        RR = 1 / 3 = 0.333
    """

    for rank, result in enumerate(results, start=1):
        if is_relevant(result["metadata"], relevant_sources):
            return 1 / rank

    return 0.0


def evaluate():

    print("\n========== RAG RETRIEVAL EVALUATION ==========\n")

    # Initialize models and vector database once
    embedding_generator = EmbeddingGenerator()

    vector_store = ChromaVectorStore(
        persist_directory=str(PROJECT_ROOT / "chroma_db")
    )

    reranker = Reranker()

    if vector_store.get_collection_count() == 0:
        raise ValueError("The vector database is empty.")

    # Evaluation metrics
    retrieval_hits = 0
    reranking_hits = 0
    reciprocal_ranks = []

    total_questions = len(EVALUATION_DATASET)

    for index, item in enumerate(EVALUATION_DATASET, start=1):

        question = item["question"]
        relevant_sources = item["relevant_sources"]

        print(f"\n{'=' * 60}")
        print(f"QUESTION {index}: {question}")
        print("=" * 60)

        # 1. Generate query embedding
        query_embedding = embedding_generator.generate_embeddings(
            [question]
        )[0]

        # 2. Retrieve top 10 chunks
        search_results = vector_store.search(
            query_embedding=query_embedding,
            n_results=10
        )

        original_results = [
            {
                "document": document,
                "metadata": metadata,
                "distance": distance,
            }
            for document, metadata, distance in zip(
                search_results["documents"][0],
                search_results["metadatas"][0],
                search_results["distances"][0],
            )
        ]

        # 3. Check original retrieval
        retrieval_hit = any(
            is_relevant(result["metadata"], relevant_sources)
            for result in original_results
        )

        if retrieval_hit:
            retrieval_hits += 1

        # 4. Rerank the retrieved candidates
        reranked_results = reranker.rerank(
            query=question,
            search_results=search_results,
            top_k=10
        )

        # 5. Check reranked top 3
        reranked_top_3 = reranked_results[:3]

        reranking_hit = any(
            is_relevant(result["metadata"], relevant_sources)
            for result in reranked_top_3
        )
        relevant_count = sum(
            1
            for result in reranked_top_3
            if is_relevant(result["metadata"], relevant_sources)
        )

        precision_at_3 = relevant_count / 3
        precision_scores = []

        if reranking_hit:
            reranking_hits += 1

        # 6. Calculate MRR using the full reranked top 10
        rr = reciprocal_rank(
            reranked_results,
            relevant_sources
        )

        reciprocal_ranks.append(rr)

        print(f"Original retrieval Hit@10: {retrieval_hit}")
        print(f"Reranked results Hit@3: {reranking_hit}")
        print(f"Reciprocal Rank: {rr:.4f}")

        print("\nReranked top 3:")

        for rank, result in enumerate(reranked_top_3, start=1):

            metadata = result["metadata"]
            precision_scores.append(precision_at_3)
            location = metadata.get(
                "page",
                metadata.get("slide", "Unknown")
            )

            print(
                f"{rank}. {metadata.get('source')} "
                f"| Location: {location} "
                f"| Score: {result['rerank_score']:.4f}"
            )

    # 7. Calculate final metrics
    hit_rate_10 = retrieval_hits / total_questions
    hit_rate_3 = reranking_hits / total_questions
    mrr = sum(reciprocal_ranks) / total_questions
    mean_precision_at_3 = sum(precision_scores) / total_questions

    print("\n\n========== FINAL EVALUATION RESULTS ==========")

    print(f"Total questions: {total_questions}")

    print(
        f"Original Retrieval Hit Rate@10: "
        f"{hit_rate_10:.2%}"
    )

    print(
        f"Reranked Hit Rate@3: "
        f"{hit_rate_3:.2%}"
    )

    print(f"Mean Reciprocal Rank (MRR): {mrr:.4f}")
    print(
        f"Mean Precision@3: "
        f"{mean_precision_at_3:.2%}"
    )

    print("\n========== EVALUATION COMPLETED ==========")


if __name__ == "__main__":
    evaluate()
