import logging
from typing import List

from qdrant_client import QdrantClient
from qdrant_client.http import models
from src.stores.vectordb.VectorDBEnums import DistanceMethodEnums
from ..VectorDBInterface import VectorDBInterface


class QdrantDB(VectorDBInterface):

    def __init__(self, db_path: str, distance_method: str):

        self.client = None
        self.db_path = db_path
        self.logger = logging.getLogger(__name__)

        if distance_method == DistanceMethodEnums.COSINE.value:
            self.distance_method = models.Distance.COSINE
        elif distance_method == DistanceMethodEnums.DOT.value:
            self.distance_method = models.Distance.DOT
        else:
            raise ValueError(f"Unsupported distance method: {distance_method}")

    def connect(self):
        try:
            self.client = QdrantClient(path=self.db_path)
            self.logger.info("Connected to Qdrant successfully.")
            return True
        except Exception as e:
            self.logger.error(f"Failed to connect to Qdrant: {e}")
            return False

    def disconnect(self):
        self.client = None
        self.logger.info("Disconnected from Qdrant.")

    def is_collection_existed(self, collection_name: str) -> bool:
        return self.client.collection_exists(collection_name=collection_name)

    def list_all_collections(self):
        return self.client.get_collections()

    def get_collection_info(self, collection_name: str):
        return self.client.get_collection(collection_name=collection_name)

    def delete_collection(self, collection_name: str):

        if self.is_collection_existed(collection_name):
            self.client.delete_collection(collection_name=collection_name)
            return True

        return False

    def create_collection(
        self,
        collection_name: str,
        embedding_size: int,
        do_reset: bool = False,
    ):

        try:

            if do_reset:
                self.delete_collection(collection_name)

            if not self.is_collection_existed(collection_name):

                self.client.recreate_collection(
                    collection_name=collection_name,
                    vectors_config=models.VectorParams(
                        size=embedding_size,
                        distance=self.distance_method,
                    ),
                )

                self.logger.info(
                    f"Collection '{collection_name}' created successfully."
                )

                return True

            self.logger.info(f"Collection '{collection_name}' already exists.")

            return False

        except Exception as e:
            self.logger.error(f"Error creating collection: {e}")
            return False

    def insert_one(
        self,
        collection_name: str,
        text: str,
        vector: list,
        metadata: dict = None,
        record_id: str = None,
    ):

        if not self.is_collection_existed(collection_name):
            self.logger.error(
                f"Collection '{collection_name}' does not exist."
            )
            return False

        try:

            record = models.Record(
                id=record_id,
                vector=vector,
                payload={
                    "text": text,
                    "metadata": metadata,
                },
            )

            self.client.upload_records(
                collection_name=collection_name,
                records=[record],
            )

            return True

        except Exception as e:
            self.logger.error(f"Error inserting record: {e}")
            return False

    def insert_many(
        self,
        collection_name: str,
        texts: List[str],
        vectors: List[list],
        metadata: List = None,
        record_ids: List = None,
        batch_size: int = 50,
    ):

        if not self.is_collection_existed(collection_name):
            self.logger.error(
                f"Collection '{collection_name}' does not exist."
            )
            return False

        if metadata is None:
            metadata = [None] * len(texts)

        if record_ids is None:
            record_ids = [None] * len(texts)

        try:

            for i in range(0, len(texts), batch_size):

                batch_texts = texts[i:i + batch_size]
                batch_vectors = vectors[i:i + batch_size]
                batch_metadata = metadata[i:i + batch_size]
                batch_ids = record_ids[i:i + batch_size]

                batch_records = [

                    models.Record(
                        id=batch_ids[index],
                        vector=batch_vectors[index],
                        payload={
                            "text": batch_texts[index],
                            "metadata": batch_metadata[index],
                        },
                    )

                    for index in range(len(batch_texts))
                ]

                self.client.upload_records(
                    collection_name=collection_name,
                    records=batch_records,
                )
            print(f"Inserted {len(texts)} vectors into {collection_name}")
            return True

        except Exception as e:
            self.logger.error(f"Error inserting batch records: {e}")
            return False

    def search_by_vector(
        self,
        collection_name: str,
        vector: list,
        limit: int = 5,
    ):

        if not self.is_collection_existed(collection_name):
            self.logger.error(
                f"Collection '{collection_name}' does not exist."
            )
            return []

        try:

            results = self.client.search(
                 collection_name=collection_name,
                 query_vector=vector,
                 limit=limit,
       )

            return [
                {
                 "text": hit.payload["text"],
                 "score": hit.score,
                 "metadata": hit.payload.get("metadata", {}),
               }
               for hit in results
          ]

        except Exception as e:
            self.logger.error(f"Search failed: {e}")
            return []