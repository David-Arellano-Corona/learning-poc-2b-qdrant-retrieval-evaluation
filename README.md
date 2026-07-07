# Learning POC #2B — Qdrant Retrieval Evaluation Dashboard

This POC evaluates Retrieval pipelines using:

- Qdrant as Vector Database
- sentence-transformers
- all-MiniLM-L6-v2
- cosine similarity
- ranx for professional Information Retrieval metrics
- simulated QA call-center documents
- metadata filtering experiments

This POC does not use RAG yet.

It does not use an LLM.

The goal is to evaluate retrieval quality before sending any context to a generative model.

---

## Why this POC exists

In previous POCs, retrieval evaluation was done in-memory and with manually implemented metrics.

That was useful for learning the intuition behind:

- Recall@K
- Precision@K
- Hit Rate@K
- MRR@K
- NDCG@K
- MAP@K

However, production systems should not rely only on handcrafted evaluation code.

This POC evolves the previous work by using:

- Qdrant for realistic vector search
- payload metadata
- metadata filters
- real embeddings
- ranx for ranking evaluation

---

## Architecture

```txt
Dataset
  ↓
Embedding Model
  ↓
Qdrant Loader
  ↓
Qdrant Collection
  ↓
Retriever
  ↓
Experiments
  ↓
Evaluator
  ↓
Dashboard