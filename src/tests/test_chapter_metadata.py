
from pathlib import Path

from vector_store.chroma_store import ChromaVectorStore

PROJECT_ROOT = Path(__file__).resolve().parents[2]

database_path = PROJECT_ROOT / "chroma_db"

vector_store = ChromaVectorStore(
    persist_directory=str(database_path)
)

collection = vector_store.collection

results = collection.get(

    include=["metadatas"]
)

print("\n========== COURSE METADATA ==========\n")

sources = set()

for metadata in results["metadatas"]:
    sources.add(metadata.get("source", "Unknown"))

for source in sorted(sources):
    print(source)

print("\n========== TOTAL CHUNKS ==========")
print(vector_store.get_collection_count())
