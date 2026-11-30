
import math
import re

from vector_store import collection


def keyword_search(query, n_results=3, thread_id=None):

    get_args = {
        "include": ["documents", "metadatas"]
    }

    if thread_id:
        get_args["where"] = {
            "thread_id": str(thread_id)
        }

    data = collection.get(**get_args)

    documents = data["documents"] or []
    email_ids = data["ids"] or []
    metadatas = data["metadatas"] or []

    if not documents:
        return []

    def tokenize(text):
        return re.findall(r"\b\w+\b", str(text).lower())

    corpus = [tokenize(doc) for doc in documents]
    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    total_docs = len(corpus)
    avg_length = sum(len(doc) for doc in corpus) / total_docs

    document_frequency = {}

    for doc in corpus:
        for word in set(doc):
            document_frequency[word] = (
                document_frequency.get(word, 0) + 1
            )

    k1 = 1.5
    b = 0.75
    scores = []

    for doc in corpus:
        term_frequency = {}

        for word in doc:
            term_frequency[word] = term_frequency.get(word, 0) + 1

        doc_length = len(doc)
        score = 0.0

        for word in query_tokens:
            frequency = term_frequency.get(word, 0)

            if frequency == 0:
                continue

            df = document_frequency.get(word, 0)

            idf = math.log(
                1 + (total_docs - df + 0.5) / (df + 0.5)
            )

            denominator = frequency + k1 * (
                1 - b + b * doc_length / avg_length
            )

            score += idf * (
                frequency * (k1 + 1) / denominator
            )

        scores.append(score)

    ranked_indices = sorted(
        range(total_docs),
        key=lambda i: scores[i],
        reverse=True
    )[:n_results]

    results = []

    for i in ranked_indices:
        if scores[i] <= 0:
            continue

        results.append({
            "email_id": email_ids[i],
            "document": documents[i],
            "metadata": metadatas[i],
            "score": float(scores[i])
        })

    return results
