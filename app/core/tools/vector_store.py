import os
import pickle
from typing import List, Tuple

import faiss
import numpy as np

from app.core.tools.embedding import embedding_tool
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Vector Store (FAISS)
# -----------------------------------
class VectorStore:
    """
    FAISS-based vector store for similarity search
    """

    def __init__(self):
        self.index_path = settings.vector_db.FAISS_INDEX_PATH
        self.metadata_path = self.index_path + ".meta"

        self.dimension = 384  # for all-MiniLM-L6-v2
        self.index = None
        self.metadata = []

        self._load_or_initialize()

    # -----------------------------------
    # 🔹 Load or Create Index
    # -----------------------------------
    def _load_or_initialize(self):
        if os.path.exists(self.index_path):
            self.index = faiss.read_index(self.index_path)

            if os.path.exists(self.metadata_path):
                with open(self.metadata_path, "rb") as f:
                    self.metadata = pickle.load(f)

            logger.info("vector_store_loaded", size=len(self.metadata))

        else:
            self.index = faiss.IndexFlatL2(self.dimension)
            self.metadata = []

            logger.info("vector_store_initialized")

    # -----------------------------------
    # 🔹 Save Index
    # -----------------------------------
    def _save(self):
        faiss.write_index(self.index, self.index_path)

        with open(self.metadata_path, "wb") as f:
            pickle.dump(self.metadata, f)

        logger.info("vector_store_saved", size=len(self.metadata))

    # -----------------------------------
    # 🔹 Add Texts
    # -----------------------------------
    def add_texts(self, texts: List[str]):
        """
        Add text data to vector store
        """

        try:
            embeddings = embedding_tool.embed_batch(texts)

            vectors = np.array(embeddings).astype("float32")

            self.index.add(vectors)

            self.metadata.extend(texts)

            self._save()

            logger.info("texts_added_to_vector_store", count=len(texts))

        except Exception as e:
            logger.error("vector_store_add_failed", error=str(e))
            raise RuntimeError("Failed to add texts to vector store") from e

    # -----------------------------------
    # 🔹 Similarity Search
    # -----------------------------------
    def search(self, query: str, top_k: int = 5) -> List[Tuple[str, float]]:
        """
        Find similar texts
        """

        try:
            query_embedding = embedding_tool.embed_text(query)
            query_vector = np.array([query_embedding]).astype("float32")

            distances, indices = self.index.search(query_vector, top_k)

            results = []

            for idx, dist in zip(indices[0], distances[0]):
                if idx < len(self.metadata):
                    results.append((self.metadata[idx], float(dist)))

            logger.info(
                "vector_search_completed",
                query=query,
                results=len(results)
            )

            return results

        except Exception as e:
            logger.error("vector_search_failed", error=str(e))
            raise RuntimeError("Vector search failed") from e


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
vector_store = VectorStore()