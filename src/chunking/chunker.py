def chunk_documents(
        documents: list[dict],
        chunk_size: int = 1000,
        chunk_overlap :int = 200
) -> list[dict]:


    """
    Split extracted documents into smaller text chunks.

    Each chunk preserves its original document metadata,
    including source filename and page number.

    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be grater than 0")

    if chunk_overlap <0:
        raise  ValueError("Chunk overlap cannot be negative")
    if chunk_overlap >= chunk_size:
        raise ValueError('chunk overlap must be smaller than chunk size')

    chunks = []

    for document in documents:

        if 'text' not in document or 'metadata' not in document:
            raise  ValueError("Each document must have 'text' and 'metadata' keys")
        text = document["text"].strip()
        metadata = document["metadata"]


        if not text:
            continue
        start = 0
        chunk_index = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            if end < len(text):
                boundary = text.rfind(" ", start, end)

                if boundary > start:
                    end = boundary
            chunk_text = text[start:end].strip()
            if chunk_text:
                chunk = {
                    'text': chunk_text,
                    'metadata':{
                        **metadata,
                        "chunk_index": chunk_index,
                    }
                }
                chunks.append(chunk)
                chunk_index += 1
            if end >= len(text):
                break
            start = end - chunk_overlap
    return  chunks