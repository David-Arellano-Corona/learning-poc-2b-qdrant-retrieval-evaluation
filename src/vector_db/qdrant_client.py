from config import (
    VECTOR_DB_HOST,
    VECTOR_DB_PORT,
    VECTOR_DB_TIMEOUT
)
from qdrant_client import QdrantClient


def create_qdrant_client() -> QdrantClient:
    return QdrantClient(
        host=VECTOR_DB_HOST,
        port=VECTOR_DB_PORT,
        timeout=VECTOR_DB_TIMEOUT
    )