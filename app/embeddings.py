from sentence_transformers import SentenceTransformer
import numpy as np
from app.config import EMBEDDING_MODEL

class EmbeddingModel:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)

    def embed(self, texts):
        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True
        )
        return np.array(embeddings)
