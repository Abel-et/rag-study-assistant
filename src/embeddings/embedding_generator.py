from sentence_transformers import SentenceTransformer

class EmbeddingGenerator:
    def __init__(
        self,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        print(f"Loading model...:{model_name} ")
        self.model = SentenceTransformer(model_name)
        print('Embedding model loaded successfully')



    def generate_embeddings(self, texts: list[str]) :
        if not texts:
            return []
        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=True,
        )
        return  embeddings
