from .VectorDBEnums import VectorDBEnums
from .providers import QdrantDB


class VectorDBProviderFactory:

    def __init__(self, config):
        self.config = config

    def create(self, provider: str):

        if provider == VectorDBEnums.QDRANT.value:
            return QdrantDB(
                db_path=self.config.QDRANT_DB_PATH,
                distance_method=self.config.QDRANT_DISTANCE_METHOD
            )

        raise ValueError(f"Unsupported VectorDB Provider: {provider}")