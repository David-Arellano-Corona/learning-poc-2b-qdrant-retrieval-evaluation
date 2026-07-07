from qdrant_client import QdrantClient
from qdrant_client.http.models import PointStruct

from src.dataset.evaluation_dataset import QADocument
from src.embeddings.embedding_model import EmbeddingModel


class QdrantLoader:
    def __init__(
        self,
        client: QdrantClient,
        collection_name: str,
        embedding_model: EmbeddingModel,
    ):
        self.client = client
        self.collection_name = collection_name
        self.embedding_model = embedding_model

    def load_documents(self, documents: list[QADocument]) -> None:
        texts = [document.text for document in documents]
        embeddings = self.embedding_model.encode_many(texts)

        points = []

        for index, (document, embedding) in enumerate(zip(documents, embeddings), start=1):
            points.append(
                PointStruct(
                    id=index,  # Qdrant requiere int unsigned o UUID
                    vector=embedding,
                    payload={
                        "document_id": document.id,  # Nuestro ID de negocio
                        "text": document.text,
                        "category": document.category,
                        "client_id": document.client_id,
                        "channel": document.channel,
                        "call_type": document.call_type,
                        "priority": document.priority,
                    },
                )
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=points,
        )