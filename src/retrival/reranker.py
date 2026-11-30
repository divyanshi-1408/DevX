
from sentence_transformers import CrossEncoder

# Load reranking model

reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def rerank_results(query, results, n_results=3):

    if not results:
        return []

    # Prepare query-document pairs
    pairs = [
        (query, result["document"])
        for result in results
    ]

    # Calculate relevance scores
    scores = reranker_model.predict(pairs)

    # Attach scores to results
    for i, result in enumerate(results):
        result["rerank_score"] = float(scores[i])

    # Sort by relevance score
    ranked_results = sorted(
        results,
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    return ranked_results[:n_results]
