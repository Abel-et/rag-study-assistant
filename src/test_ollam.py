from generation.ollama_client import OllamaClient

llm = OllamaClient()
answer = llm.generate(
    "Explain distributed system in simple terms"
    "give one practical university level example"
)
print("\n===== LLM RESPONSE =====")
print(answer)