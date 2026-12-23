from pathlib import Path
import hashlib
from anyio.streams import file

from document_loader.pdf_loader import load_pdf
from document_loader.ppt_loader import  load_ppt
from document_loader.pptx_loader import load_pptx



def load_document(file_path: str)-> list[dict]:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"{file_path} does not exist")
    extension = path.suffix.lower()

    print("Processing file....",path.name)
    print(f"Detected file type: { extension}")

    if extension == ".pptx":
        documents = load_pptx(str(file_path))
    elif extension == ".ppt":
        documents = load_ppt(str(file_path))
    elif extension == ".pdf":
        documents = load_pdf(str(file_path))
    else:
        raise ValueError(f"{extension} is not a supported file type")
    return  documents



# load course documents
def load_course_documents(course_directory: str) -> list[dict]:
    course_path = Path(course_directory)

    if not course_path.exists():
        raise FileNotFoundError(f"{course_directory} does not exist")

    if not course_path.is_dir():
        raise NotADirectoryError(f"{course_path} does not exist")

    supported_formats = {".pdf", ".ppt", ".pptx"}

    files = sorted(
        file
        for file in course_path.rglob("*")
        if file.is_file()
        and file.suffix.lower() in supported_formats
    )

    if not files:
        print("No supported file type found")
    all_documents = []
    seen_hashes = {}
    skipped_files = []
    print(f'\n found {len(files)} course documents')

    for file in files:
        file_hash = calculate_file_hash(file)

        if file_hash in seen_hashes:
            print(f"skipped file {file.name}")
            print(f"original file: {seen_hashes[file_hash]}")
            skipped_files.append(file.name)
            continue
        seen_hashes[file_hash] = file.name


        documents = load_document(str(file))
        for document in documents:
            document['metadata']['course_id'] = course_path.name
        all_documents.extend(documents)
    print("\n================================")
    print("COURSE INGESTION COMPLETED")
    print(f"Total files processed: {len(files)}")
    print(f"Total documents extracted: {len(all_documents)}")
    return all_documents


def calculate_file_hash(file_path: Path) -> str:
    """
    calcuate    SHA-256 hash of file
    :param file_path:
    :return:
    """

    sha256 = hashlib.sha256()
    with file_path.open('rb') as file:
        for block in iter(lambda :file.read(1024*1024),b""):
            sha256.update(block)
    return sha256.hexdigest()