from pathlib import Path
from collections import Counter
from document_loader.document_loader import load_course_documents
from chunking.chunker import chunk_documents


PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
course_path = PROJECT_ROOT / "data" / "courses"/"distributed_software_systems"

documents = load_course_documents(str(course_path))

chunks = chunk_documents(
    documents,
    chunk_size=1000,
    chunk_overlap=200
)


print("\n========== CHUNKING RESULTS ==========")
print(f"Extracted documents: {len(documents)}")
print(f"Generated chunks: {len(chunks)}")

# Step 3: Count chunks by source
source_counts = Counter(
    chunk["metadata"]["source"]
    for chunk in chunks
)

print("\n========== CHUNKS PER FILE ==========")

for source, count in sorted(source_counts.items()):
    print(f"{source}: {count} chunks")

# Step 4: Inspect metadata
print("\n========== SAMPLE CHUNK ==========")

sample = chunks[0]

print("Text:")
print(sample["text"][:300])

print("\nMetadata:")
print(sample["metadata"])
