import hashlib

from tomlkit import source


def generate_chunk_id(chunk:dict) -> str:
    """

    Generate a stabel unique Id for a document
    :param chunk:
    :return:
    """

    metadata = chunk["metadata"]
    course_id = metadata["course_id"]
    chunk_index = metadata["chunk_index"]

    location = (
        f"page_{metadata['page']}"
        if "page" in metadata else f"slide_{metadata['slide']}"
    )

    unique_string = (
        f"{course_id}:"
        f"{source}:"
        f"{location}"
        f"chunk{chunk_index}"
    )

    chunk_hash = hashlib.sha256(
        unique_string.encode("utf-8")
    ).hexdigest()

    return chunk_hash