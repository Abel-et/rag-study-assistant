from pathlib import Path

from document_loader.document_loader import load_course_documents
from chunking.chunker import chunk_documents
from vector_store.id_generator import generate_chunk_id
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
course_path = PROJECT_ROOT / "data" / "courses"/"distributed_software_systems"

documents = load_course_documents(str(course_path))
chunks = chunk_documents(documents)

chunk_ids = [
    generate_chunk_id(chunk)
    for chunk in chunks
]
print("\n========== ID GENERATOR TEST ==========")

print(f"Total chunks: {len(chunks)}")
print(f"Generated IDs: {len(chunk_ids)}")
print(f"Unique IDs: {len(set(chunk_ids))}")

print("\nFirst 5 IDs:")


for chunk_id in chunk_ids[:5]:
    print(chunk_id)


# Check uniqueness
assert len(chunk_ids) == len(set(chunk_ids)), (
    "Duplicate chunk IDs found!"
)

# Check deterministic behavior
first_id = generate_chunk_id(chunks[0])
second_id = generate_chunk_id(chunks[0])

assert first_id == second_id, (
    "ID generation is not deterministic!"
)

print("\nAll ID generator tests passed!")

print("\n========== DUPLICATE ID DIAGNOSTICS ==========")

identity_keys = []

for chunk in chunks:
    metadata = chunk["metadata"]

    location = (
        f"page_{metadata['page']}"
        if "page" in metadata
        else f"slide_{metadata['slide']}"
    )

    identity = (
        metadata["course_id"],
        metadata["source"],
        location,
        metadata["chunk_index"]
    )

    identity_keys.append(identity)

counts = Counter(identity_keys)

duplicates = {
    identity: count
    for identity, count in counts.items()
    if count > 1
}

print(f"Duplicate identities: {len(duplicates)}")

for identity, count in list(duplicates.items())[:10]:
    print(f"\nIdentity: {identity}")
    print(f"Occurrences: {count}")

    for chunk in chunks:
        metadata = chunk["metadata"]

        location = (
            f"page_{metadata['page']}"
            if "page" in metadata
            else f"slide_{metadata['slide']}"
        )

        current_identity = (
            metadata["course_id"],
            metadata["source"],
            location,
            metadata["chunk_index"]
        )

        if current_identity == identity:
            print("Text:", chunk["text"][:150])