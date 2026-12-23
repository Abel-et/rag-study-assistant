from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path: str) -> list[dict]:
    """
    Extract text from a PDF page by page.

    Returns a list of dictionaries containing:
    - text
    - source
    - page

    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File {file_path} does not exist")

    if path.suffix != ".pdf":
        raise ValueError("provided file is not a PDF")


    reader = PdfReader(str(path))


    documents = []

    for page_number , page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if not text.strip():
            continue

        document = {
            "text": text,
            "metadata":{
                "source": path.name,
                "file_type": "pdf",
                "page": page_number,
            }
        }


        documents.append(document)
    return  documents

