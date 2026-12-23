from ollama import Client

class OllamaClient:

    def __init__(self,model_name: str = 'llama3.2:3b', host: str = "http://localhost:11434"):
        self.model_name = model_name
        self.client = Client(host= host)
        print(f'Ollama Client initialized: {model_name}')

    def generate(self, prompt: str)->str:
        response = self.client.chat(
            model= self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        return response.message.content