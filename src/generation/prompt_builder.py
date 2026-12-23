
def build_rag_prompt(
    question: str,
    retrieved_chunks: list[dict]
) -> str:

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not retrieved_chunks:
        raise ValueError("No relevant context was retrieved.")

    context_parts = []

    for index, chunk in enumerate(retrieved_chunks, start=1):
        metadata = chunk["metadata"]
        document = chunk["document"]

        source = metadata.get("source", "Unknown source")
        page = metadata.get("page", "Unknown page")

        context = f"""
Context {index}
Source: {source}
Page: {page}

{document}
"""
        context_parts.append(context)

    context = "\n".join(context_parts)

    prompt = f"""
You are an expert university study assistant.

Your responsibility is to help students understand
their lecture materials and prepare for examinations.

STRICT ANSWERING RULES:

1. Answer the exact question asked by the student.
2. Do not replace the question with a related question.
3. Use only information supported by the supplied context.
4. If the context does not directly answer the question,
   clearly say that the provided lecture passages do not
   contain enough information.
5. Do not invent definitions, facts, examples, or citations.
6. Avoid repeating the same information.
7. Explain concepts in simple academic language.
8. Organize answers with headings and bullet points
   when appropriate.
9. Cite the relevant source page numbers in your answer.
10. Do not claim that unrelated passages directly answer
    the question.

LECTURE CONTEXT:
{context}

STUDENT QUESTION:
{question}

Write a clear, accurate answer:
"""

    return prompt
