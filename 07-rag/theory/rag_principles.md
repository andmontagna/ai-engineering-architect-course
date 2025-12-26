# RAG Principles

## 1. Why RAG
Large language models may:
- hallucinate facts,
- rely on outdated knowledge,
- fail to cite sources.

RAG mitigates these risks using the retrieved documents.

---

## 2. The RAG Loop
A minimal RAG system performs:
1. Index documents
2. Retrieve relevant context for a query
3. Generate an answer conditioned on that context
4. Log signals for monitoring and improvement

---

## 3. Chunking and Indexing
Chunking influences:
- retrieval relevance,
- context coherence,
- latency and storage cost.

Indexing strategies include:
- lexical search (e.g., BM25-like)
- vector search (embeddings)
- hybrid search

---

## 4. Evaluation
RAG must be evaluated at two layers:
- Retrieval quality (are the right chunks retrieved?)
- Answer quality (is the response correct and grounded?)

Monitoring should treat retrieval failure as a first-class failure.

---

## 5. Business Implications
RAG systems support:
- knowledge-intensive workflows,
- customer support,
- internal productivity tools.

They also provide governance benefits by enabling citations and audits.