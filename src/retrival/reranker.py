
import re
import math


def rerank_results(query, results, n_results=3):

    if not results:
        return []

    query_words = set(
        re.findall(r"\b\w+\b", query.lower())
    )

    if not query_words:
        return results[:n_results]

    for result in results:

        document_words = set(
            re.findall(
                r"\b\w+\b",
                result["document"].lower()
            )
        )

        common_words = query_words.intersection(document_words)

        score = len(common_words) / math.sqrt(
            len(query_words) * max(len(document_words), 1)
        )

        result["rerank_score"] = score

    ranked_results = sorted(
        results,
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    return ranked_results[:n_results]
