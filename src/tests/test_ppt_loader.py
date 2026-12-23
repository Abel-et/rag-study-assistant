from document_loader.ppt_loader import load_ppt
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ppt_path = PROJECT_ROOT / "data" / "raw" /"CH3_Process.ppt"
documents = load_ppt(ppt_path)

print(f"\n Total slide extracted: {len(documents)}")

for document in documents[:3]:
    print("\n----------------------------")
    print("Metadata:", document["metadata"])
    print("Extracted text:")
    print(document["text"][:500])