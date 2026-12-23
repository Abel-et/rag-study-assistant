from sentence_transformers import CrossEncoder

class Reranker:
    def __init__(self, model_name: str = "BAAI/bge-reranker-base"):
        print(f'loading model: {model_name}')
        self.model = CrossEncoder(
            model_name,
            max_length=512,
            device="cpu",
        )

        print('Reranker model loaded successfully')
    def rerank(
            self,
            query: str,
            search_results: dict,
            top_k: int = 3
               ) -> list[dict]:
        if top_k <= 0:
            raise ValueError("top_k must be greater than 0")
        documents = search_results['documents'][0]
        distances = search_results['distances'][0]
        metadatas = search_results['metadatas'][0]


        if not documents:
            return []
        pairs = [
            (query, document)
            for document in documents
        ]

        scores = self.model.predict(
            pairs,
            batch_size=8,
            show_progress_bar=True
        )

        ranked_results = []
        for document, metadata,distance, score in zip(
            documents,
            metadatas,
            distances,
            scores
        ):
            ranked_results.append({
                'document':document,
                'metadata': metadata,
                'vector_distance': distance,
                'rerank_score': score

            }

            )

        ranked_results.sort(
            key=lambda result: result['rerank_score'], reverse=True
        )
        return ranked_results[:top_k]
