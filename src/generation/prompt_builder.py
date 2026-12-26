
def build_rag_prompt(
    question: str,
    retrieved_chunks: list[dict]
) -> str:

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not retrieved_chunks:
        raise ValueError("No relevant context was retrieved.")

    context_parts = []

    for index, chunk in enumerate(
        retrieved_chunks,
        start=1
    ):

        metadata = chunk["metadata"]
        document = chunk["document"]

        source = metadata.get("source", "Unknown source")

        if "page" in metadata:
            location = f"Page {metadata['page']}"
        elif "slide" in metadata:
            location = f"Slide {metadata['slide']}"
        else:
            location = "Unknown location"

        context = f"""
[Context {index}]
Source: {source}
Location: {location}

{document}
"""

        context_parts.append(context)

    context = "\n".join(context_parts)

    prompt = f"""
You are an expert university study assistant.

Your task is to help students understand their lecture
materials and prepare for examinations.

STRICT ANSWERING RULES:

1. Answer the exact question asked by the student.

2. Use only information supported by the supplied
   lecture context.

3. If the context does not contain enough information
   to answer, clearly explain this limitation.

4. Never invent facts, definitions, examples,
   or references.

5. Explain concepts using clear and simple
   academic language.

6. Organize answers with headings and bullet points
   when appropriate.

7. Avoid unnecessary repetition.

8. When explaining a concept, provide a useful example
   only if the context supports it.

9. Cite the original source and its page or slide
   number when using information from the context.

10. Do not cite a source that does not support
    the statement.

LECTURE CONTEXT:

{context}

STUDENT QUESTION:

{question}

Provide a clear, accurate, well-organized answer.
"""

    return prompt
