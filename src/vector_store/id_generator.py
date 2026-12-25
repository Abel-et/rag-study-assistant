
import hashlib


def generate_chunk_id(chunk: dict) -> str:
    """
    Generate a stable, unique ID for a document chunk.
    """

    metadata = chunk["metadata"]

    course_id = metadata["course_id"]
    source_name = metadata["source"]
    chunk_index = metadata["chunk_index"]

    location = (
        f"page_{metadata['page']}"
        if "page" in metadata
        else f"slide_{metadata['slide']}"
    )

    unique_string = (
        f"{course_id}:"
        f"{source_name}:"
        f"{location}:"
        f"chunk_{chunk_index}"
    )

    return hashlib.sha256(
        unique_string.encode("utf-8")
    ).hexdigest()
