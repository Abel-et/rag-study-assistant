from pathlib import Path

from sentence_transformers.sentence_transformer.losses import embed_distill

from document_loader.document_loader import load_course_documents
from chunking.chunker import chunk_documents
from embeddings import embedding_generator
from embeddings.embedding_generator import  EmbeddingGenerator
from vector_store.chroma_store import ChromaVectorStore


PROJECT_ROOT = Path(__file__).resolve().parents[2]
COURSE_PATH = PROJECT_ROOT / "data" / "courses"/"distributed_software_systems"



CHROMA_PATH = PROJECT_ROOT / "chroma_db"

def test_course_ingestion():
    print(" =========== Course Ingestion Test ===========")
    documents = load_course_documents(COURSE_PATH)

    print(f"\n Documents Extracted: {len(documents)}")

    chunks = chunk_documents(
        documents,
        chunk_size=1000,
        chunk_overlap=200
    )

    print(f'chunks generated : {len(chunks)}')


    from vector_store.id_generator import generate_chunk_id
    chunk_ids = [generate_chunk_id(chunk) for chunk in chunks]

    assert len(chunk_ids) == len(set(chunk_ids)),(
        "duplicate chunk ids detected"
    )

    embedding_generator = EmbeddingGenerator()
    texts = [chunk['text'] for chunk in chunks]


    embeddings = embedding_generator.generate_embeddings(texts)
    print(f"Embedding generated : {len(embeddings)}")
    print(f"Embedding size : {embeddings.shape[1]}")

    vector_store = ChromaVectorStore(
        persist_directory=str(CHROMA_PATH)
    )

    result = vector_store.add_documents(
        chunks= chunks,
        embeddings = embeddings
    )
    stored_count = vector_store.get_collection_count()

    print("\n ----------------Ingestion result")
    print(f"Chunks generated: {len(chunks)}")
    print(f"Chunks stored/updated: {result['upserted']}")
    print(f"Total ChromaDB records: {stored_count}")

    assert stored_count == len(chunks), (
        f"Expected {len(chunks)} records, got {stored_count}"
    )

    print("\nSUCCESS: All course chunks stored in ChromaDB!")


if __name__ == "__main__":
    test_course_ingestion()