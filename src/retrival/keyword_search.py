

from rank_bm25 import BM25Okapi
from vector_store import collection


def keyword_search(query, n_results=3, thread_id=None):

    # Get stored emails
    get_args = {
        "include": ["documents", "metadatas"]
    }

    # Apply thread filter
    if thread_id:
        get_args["where"] = {
            "thread_id": str(thread_id)
        }

    data = collection.get(**get_args)

    documents = data["documents"]
    email_ids = data["ids"]
    metadatas = data["metadatas"]

    if not documents:
        return []

    tokenized_corpus = [
        doc.lower().split() for doc in documents
    ]

    bm25 = BM25Okapi(tokenized_corpus)

    tokenized_query = query.lower().split()
    scores = bm25.get_scores(tokenized_query)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:n_results]

    results = []

    for i in ranked_indices:
        results.append({
            "email_id": email_ids[i],
            "document": documents[i],
            "metadata": metadatas[i],
            "score": float(scores[i])
        })

    return results
