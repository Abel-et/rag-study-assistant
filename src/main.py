from document_loader .pdf_loader import load_pdf
from pathlib import  Path
from chunking.chunker import  chunk_documents
from embeddings.embedding_generator import EmbeddingGenerator
from vector_store.chroma_store import ChromaVectorStore
from retrieval.reranker import Reranker
from generation.prompt_builder import build_rag_prompt
from generation.ollama_client import OllamaClient
PROJECT_ROOT = Path(__file__).resolve().parent.parent
def main ():
    print('semester ai study assitant')
    pdf_path = PROJECT_ROOT / "data" / "raw" / "Floating_Point_Representation_Corrected.pdf"
    documents = load_pdf(str(pdf_path))
    chunks = chunk_documents(
        documents,
        chunk_size=1000,
        chunk_overlap=200
    )
    #extract chunk text
    texts = [
        chunk['text'] for chunk in chunks
    ]
    embedding_generator = EmbeddingGenerator()
    embeddings = embedding_generator.generate_embeddings(texts)


    database_path = PROJECT_ROOT/ 'chroma_db'

    vector_store = ChromaVectorStore(
        persist_directory=str(database_path)
    )

    vector_store.add_documents(
        chunks,
        embeddings
    )


    question = input('Enter your question : ')
    print(f'Student Question: {question}')

    question_embedding = embedding_generator.generate_embeddings([question])[0]

    search_results= vector_store.search(
        question_embedding,
        n_results=10
    )

    print("\nINITIAL RETRIEVAL COMPLETED")
    print("Candidates retrieved:", len(search_results["documents"][0]))

    reranker = Reranker()
    reranker_results= reranker.rerank(
        query=question,
        search_results=search_results,
        top_k=3
    )

    llm = OllamaClient()
    prompt = build_rag_prompt(
        question,
        reranker_results
    )

    answer = llm.generate(prompt)
    print("\n========== RAG ANSWER ==========\n")
    print(answer)

    # STEP 7: Display retrieved sources
    print("\n========== SOURCES ==========\n")

    for chunk in reranker_results:
        metadata = chunk["metadata"]

        print(
            f"Source: {metadata['source']} | "
            f"Page: {metadata['page']}"
        )


if __name__ == "__main__":
    main()