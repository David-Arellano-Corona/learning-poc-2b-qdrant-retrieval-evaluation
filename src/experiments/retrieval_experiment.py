from dataclasses import dataclass

from src.dataset.evaluation_dataset import EvaluationQuery
from src.retrieval.base_retriever import BaseRetriver

@dataclass(frozen=True)
class RetrievalExperiment:
    name: str
    top_k: int
    use_metadata_filtering: bool

class RetrievalExperimentRunner:
    def __init__(self, retriever:BaseRetriver):
        self.retriever = retriever
    
    def run(
        self, 
        experiment: RetrievalExperiment,
        queries: list[EvaluationQuery]
    ) -> dict[str, dict[str, float]]:
        run_results = {}
        
        for query in queries:
            metadata_filter = (
                query.metadata_filter
                if experiment.use_metadata_filtering
                else None
            )
            
            retrieved_documents = self.retriever.retrieve(
                query_text=query.text,
                top_k=experiment.top_k,
                metadata_filter=metadata_filter
            )
            
            run_results[query.id] = retrieved_documents
        
        return run_results    