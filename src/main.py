from pathlib import Path



from embeddings.embedding_generator import EmbeddingGenerator
from vector_store.chroma_store import ChromaVectorStore
from retrieval.reranker import Reranker
from generation.prompt_builder import build_rag_prompt
from generation.ollama_client import  OllamaClient

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def main():
    print("\n ============ SEMESTER AI STUDY ASSISTANT ============")
    database_path = PROJECT_ROOT/ "chroma_db"
    vector_store = ChromaVectorStore(
        persist_directory=str(database_path)
    )
    total_chunks = vector_store.get_collection_count()

    if total_chunks == 0:
        raise ValueError("The course database is empty "
                         "Run the course ingestion test first")
    print(f'Course database connected successfully.{ total_chunks } are registered')


    embedding_generator = EmbeddingGenerator()
    reranker = Reranker()
    llm = OllamaClient()
    print("\n study assistant is ready")


    while True:
        question = input(
            "\n  Ask (or type 'exit' ) :  "
        ).strip()

        if question.lower() in ['exit', 'quit']:
            print('\n Thank you for studying with me .Goodbye !')
            break
        if not question:
            print("please Enter a question or something in your mind about distributed system!")
            continue

        question_embedding = (
            embedding_generator.generate_embeddings([question])[0]
        )

        search_results = vector_store.search(
            query_embedding=question_embedding,
            n_results=10
        )
        print("\n Initial retrieval completed."
              f'\n Candidates retrieved: {len(search_results['documents'][0])}')

        reranked_results = reranker.rerank(
            query=question,
            search_results= search_results,
            top_k = 5
        )
        prompt = build_rag_prompt(question , reranked_results)
        answer = llm.generate(prompt)

        print("\n ============== RAG ANSWER =================")
        print(answer)
        print('\n ======= Sources ============')
        for index, chunk in enumerate(reranked_results, start= 1):
            metadata = chunk['metadata']
            source = metadata.get(
                'source', 'Unknown'
            )
            location = (
                f"page{ metadata['page']}"
                if 'page' in metadata
                else f' slide {metadata['slide']}'
                if 'slide' in metadata
                else 'Location Unknown'
            )
            print(
                f'{index}.{source} |{location}'
            )

if __name__ == "__main__":
    main()