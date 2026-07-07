from qdrant_client import QdrantClient
from qdrant_client.http.models import FieldCondition, Filter, MatchValue

from src.embeddings.embedding_model import EmbeddingModel
from src.retrieval.base_retriever import BaseRetriver


class QdrantRetriever(BaseRetriver):
    def __init__(
        self,
        client: QdrantClient,
        collection_name: str,
        embedding_model: EmbeddingModel,
    ):
        self.client = client
        self.collection_name = collection_name
        self.embedding_model = embedding_model

    def retrieve(
        self,
        query_text: str,
        top_k: int,
        metadata_filter: dict | None = None,
    ) -> dict[str, float]:
        query_vector = self.embedding_model.encode(query_text)
        qdrant_filter = self._build_filter(metadata_filter)

        response = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector,
            query_filter=qdrant_filter,
            limit=top_k,
            with_payload=True,
        )

        return {
            str(point.payload["document_id"]): float(point.score)
            for point in response.points
        }

    def _build_filter(self, metadata_filter: dict | None) -> Filter | None:
        if not metadata_filter:
            return None

        conditions = [
            FieldCondition(
                key=key,
                match=MatchValue(value=value),
            )
            for key, value in metadata_filter.items()
        ]

        return Filter(must=conditions)