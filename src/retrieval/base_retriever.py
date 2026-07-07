from abc import ABC, abstractmethod

class BaseRetriver(ABC):
    @abstractmethod
    def retrieve(
        self,
        query_text: str,
        top_k: int,
        metadata_filter: dict | None = None
    ):
        pass