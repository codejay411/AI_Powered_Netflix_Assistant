import os
from typing import List

from sentence_transformers import SentenceTransformer

from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Embedding Tool
# -----------------------------------
class EmbeddingTool:
    """
    Generates embeddings for text using Sentence Transformers
    """

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        try:
            self.model = SentenceTransformer(model_name)
            logger.info("embedding_model_loaded", model=model_name)
        except Exception as e:
            logger.error("embedding_model_load_failed", error=str(e))
            raise

    # -----------------------------------
    # 🔹 Single Text Embedding
    # -----------------------------------
    def embed_text(self, text: str) -> List[float]:
        """
        Convert single text → embedding vector
        """
        try:
            embedding = self.model.encode(text).tolist()

            logger.info("text_embedded", text_preview=text[:50])

            return embedding

        except Exception as e:
            logger.error("embedding_failed", error=str(e))
            raise RuntimeError("Embedding failed") from e

    # -----------------------------------
    # 🔹 Batch Embedding
    # -----------------------------------
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Convert multiple texts → embeddings
        """
        try:
            embeddings = self.model.encode(texts)

            logger.info("batch_embedding_created", count=len(texts))

            return [emb.tolist() for emb in embeddings]

        except Exception as e:
            logger.error("batch_embedding_failed", error=str(e))
            raise RuntimeError("Batch embedding failed") from e


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
embedding_tool = EmbeddingTool()