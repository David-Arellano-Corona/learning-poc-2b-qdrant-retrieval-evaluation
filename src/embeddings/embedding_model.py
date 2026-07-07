from config import EMBEDDING_MODEL
from sentence_transformers import SentenceTransformer

class EmbeddingModel:
    def __init__(self, model_name = EMBEDDING_MODEL):
        self.model_name = model_name
        self.model = SentenceTransformer(model_name)
    
    @property
    def dimension(self) -> int:
        return self.model.get_embedding_dimension()
    
    def encode(self, text:str) -> list[float]:
        embedding = self.model.encode(text, normalize_embeddings=True)
        return embedding.tolist()        
    
    def encode_many(self, texts: list[str]) -> list[list[float]]:
        embeddings = self.model.encode(texts, normalize_embeddings=True)
        return embeddings.tolist()