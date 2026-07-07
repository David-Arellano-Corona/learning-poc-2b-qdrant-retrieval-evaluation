from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams

class QdrantCollectionManager:
    def __init__(self, client:QdrantClient, collection_name:str, vector_size:int):
        self.client = client
        self.collection_name = collection_name
        self.vector_size = vector_size
    
    def recreate_collection(self) ->None:
        if self.client.collection_exists(self.collection_name):
            self.client.delete_collection(self.collection_name)
        
        self.client.create_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=self.vector_size,
                distance=Distance.COSINE
            )
        )    