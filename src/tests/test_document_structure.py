
from pathlib import Path
from collections import defaultdict

from document_loader.document_loader import load_course_documents
from tests.test_document_loader import course_path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

course_path = (
    PROJECT_ROOT
    / "data"
    / "courses"
    / "distributed_software_systems"
)


documents = load_course_documents(str(course_path))
documents_by_source = defaultdict(list)

for document in documents:
    metadata = document['metadata']
    source = metadata.get('source','Unknown')
    documents_by_source[source].append(document)

print("\n ============== Document Structure ==============")
for source, source_Document in documents_by_source.items():
    print('\n' + "=" *70)
    print("Source: " + source)
    print("Extracted Page/slides: ", len(source_Document))
    print('= '*70)
for document in documents_by_source[:2]:
    metadata = document['metadata']
    location = metadata.get(
        'page',
        metadata.get("slide",'Unknown')
    )
    print(f'\n Location : {location}')
    print(document['text'][:700])
print("\nPOSSIBLE CHAPTER HEADINGS:")

for document in source_Document:
    text = document['text']
    for line in text.splitlines():
        line = line.strip()
        if 'chapter' in line.lower() and len(line) < 150:
            print(line)
print("\n========== INSPECTION COMPLETED ==========")