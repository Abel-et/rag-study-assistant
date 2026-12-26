from document_loader.document_loader import  load_course_documents
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
course_path = PROJECT_ROOT / "data"/"courses"/"distributed_software_systems"


documents = load_course_documents(str(course_path))



print("\n========== EXTRACTION SUMMARY ==========")

print(f"Total extracted documents: {len(documents)}")

for document in documents[:5]:

    metadata = document["metadata"]

    print("\n--------------------------------")
    print(f"Source: {metadata['source']}")
    print(f"Format: {metadata['file_type']}")

    if "page" in metadata:
        print(f"Page: {metadata['page']}")

    if "slide" in metadata:
        print(f"Slide: {metadata['slide']}")

    print("Text:")
    print(document["text"][:300])

from collections import Counter

print("\n========== DOCUMENT STATISTICS ==========")

source_counts = Counter(
    document["metadata"]["source"]
    for document in documents
)

for source, count in sorted(source_counts.items()):
    print(f"{source}: {count} extracted units")

print("\n========== FORMAT STATISTICS ==========")

format_counts = Counter(
    document["metadata"]["file_type"]
    for document in documents
)

for file_type, count in format_counts.items():
    print(f"{file_type.upper()}: {count} extracted units")

print("\n========== METADATA INSPECTION ==========")

for document in documents[:3]:
    print(document["metadata"])