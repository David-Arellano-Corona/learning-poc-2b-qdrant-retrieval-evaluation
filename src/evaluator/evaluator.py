from ranx import Qrels, Run, evaluate

from src.dataset.evaluation_dataset import EvaluationQuery

class RetrievalEvaluator:
    def __init__(self, queries:list[EvaluationQuery]):
        self.queries = queries
        self.qrels = self._build_qrels(queries)
    
    def evaluate_run(
        self,
        run_name: str,
        run_results: dict[str, dict[str, float]],
        top_k: int
    ) -> dict[str, float]:
        run = Run(
            run_results, 
            name= run_name
        )  
        
        metrics = [
            f"recall@{top_k}",
            f"precision@{top_k}",
            f"hit_rate@{top_k}",
            f"mrr@{top_k}",
            f"ndcg@{top_k}",
            f"map@{top_k}"
        ]
        
        return evaluate(
            self.qrels,
            run,
            metrics
        )
    
    def _build_qrels(self, queries:list[EvaluationQuery]):
        qrels_dict = {}
        
        for query in queries:
            qrels_dict[query.id] = {
                document_id:1
                for document_id in query.relevant_document_ids
            } 
        return Qrels(qrels_dict)       