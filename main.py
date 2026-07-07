from src.dataset.evaluation_dataset import get_documents, get_queries
from src.embeddings.embedding_model import EmbeddingModel
from src.evaluator.evaluator import RetrievalEvaluator
from src.experiments.retrieval_experiment import (
    RetrievalExperiment,
    RetrievalExperimentRunner,
)
from src.reports.dashboard import RetrievalDashboard
from src.retrieval.qdrant_retriever import QdrantRetriever
from src.vector_db.qdrant_client import create_qdrant_client
from src.vector_db.qdrant_collection import QdrantCollectionManager
from src.vector_db.qdrant_loader import QdrantLoader


COLLECTION_NAME = "qa_calls_retrieval_poc_2b"


def main() -> None:
    print("Loading dataset...")
    documents = get_documents()
    queries = get_queries()

    print("Loading embedding model...")
    embedding_model = EmbeddingModel()

    print("Connecting to Qdrant...")
    qdrant_client = create_qdrant_client()

    print("Recreating Qdrant collection...")
    collection_manager = QdrantCollectionManager(
        client=qdrant_client,
        collection_name=COLLECTION_NAME,
        vector_size=embedding_model.dimension,
    )
    collection_manager.recreate_collection()

    print("Loading documents into Qdrant...")
    loader = QdrantLoader(
        client=qdrant_client,
        collection_name=COLLECTION_NAME,
        embedding_model=embedding_model,
    )
    loader.load_documents(documents)

    retriever = QdrantRetriever(
        client=qdrant_client,
        collection_name=COLLECTION_NAME,
        embedding_model=embedding_model,
    )

    experiment_runner = RetrievalExperimentRunner(retriever)
    evaluator = RetrievalEvaluator(queries)
    dashboard = RetrievalDashboard()

    experiments = [
        RetrievalExperiment(
            name="dense_top_3",
            top_k=3,
            use_metadata_filtering=False,
        ),
        RetrievalExperiment(
            name="dense_top_5",
            top_k=5,
            use_metadata_filtering=False,
        ),
        RetrievalExperiment(
            name="dense_top_10",
            top_k=10,
            use_metadata_filtering=False,
        ),
        RetrievalExperiment(
            name="dense_metadata_top_3",
            top_k=3,
            use_metadata_filtering=True,
        ),
        RetrievalExperiment(
            name="dense_metadata_top_5",
            top_k=5,
            use_metadata_filtering=True,
        ),
        RetrievalExperiment(
            name="dense_metadata_top_10",
            top_k=10,
            use_metadata_filtering=True,
        ),
    ]

    report_rows = []

    for experiment in experiments:
        print(f"Running experiment: {experiment.name}")

        run_results = experiment_runner.run(
            experiment=experiment,
            queries=queries,
        )

        metrics = evaluator.evaluate_run(
            run_name=experiment.name,
            run_results=run_results,
            top_k=experiment.top_k,
        )

        report_rows.append(
            {
                "experiment": experiment.name,
                "top_k": experiment.top_k,
                "metadata_filtering": experiment.use_metadata_filtering,
                **metrics,
            }
        )

    df = dashboard.build_metrics_table(report_rows)
    dashboard.print_report(df)
    dashboard.print_diagnostics(df)


if __name__ == "__main__":
    main()