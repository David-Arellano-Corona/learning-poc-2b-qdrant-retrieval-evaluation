import pandas as pd


class RetrievalDashboard:
    def build_metrics_table(
        self,
        results: list[dict],
    ) -> pd.DataFrame:
        df = pd.DataFrame(results)

        metric_columns = [
            column
            for column in df.columns
            if column not in {"experiment", "top_k", "metadata_filtering"}
        ]

        ordered_columns = [
            "experiment",
            "top_k",
            "metadata_filtering",
            *metric_columns,
        ]

        return df[ordered_columns]

    def print_report(self, df: pd.DataFrame) -> None:
        print("\n=== Retrieval Evaluation Dashboard ===\n")
        print(df.to_markdown(index=False))

    def print_diagnostics(self, df: pd.DataFrame) -> None:
        print("\n=== Automatic Diagnostics ===\n")

        for _, row in df.iterrows():
            experiment = row["experiment"]

            print(f"\nExperiment: {experiment}")

            recall = self._get_metric_value(row, "recall")
            precision = self._get_metric_value(row, "precision")
            mrr = self._get_metric_value(row, "mrr")
            ndcg = self._get_metric_value(row, "ndcg")

            if recall is not None and recall < 0.70:
                print("- Recall bajo → candidate retrieval insuficiente.")

            if precision is not None and precision < 0.50:
                print("- Precision baja → mucho ruido en los resultados.")

            if mrr is not None and mrr < 0.70:
                print("- MRR bajo → los documentos relevantes aparecen tarde.")

            if ndcg is not None and ndcg < 0.70:
                print("- NDCG bajo → ranking deficiente.")

            if row["metadata_filtering"]:
                print("- Metadata filtering puede mejorar precision, pero también puede bajar recall.")

    def _get_metric_value(self, row, metric_name: str) -> float | None:
        for column in row.index:
            if column.startswith(metric_name + "@"):
                return float(row[column])

        return None