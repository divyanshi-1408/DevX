
from search import search_emails
from keyword_search import keyword_search


def hybrid_search(query, n_results=3, thread_id=None):

    # Semantic search
    semantic_results = search_emails(
        query,
        n_results=10,
        thread_id=thread_id
    )

    # Keyword search
    keyword_results = keyword_search(
        query,
        n_results=10,
        thread_id=thread_id
    )

    combined = {}

    def add_results(results, source):

        for rank, result in enumerate(results, start=1):

            if source == "semantic":
                email_id = result["id"]
                document = result["document"]
                metadata = result["metadata"]
            else:
                email_id = result["email_id"]
                document = result["document"]
                metadata = result["metadata"]

            if email_id not in combined:
                combined[email_id] = {
                    "email_id": email_id,
                    "document": document,
                    "metadata": metadata,
                    "score": 0
                }

            combined[email_id]["score"] += 1 / (60 + rank)

    semantic_list = []

    for i in range(len(semantic_results["ids"][0])):
        semantic_list.append({
            "id": semantic_results["ids"][0][i],
            "document": semantic_results["documents"][0][i],
            "metadata": semantic_results["metadatas"][0][i]
        })

    add_results(semantic_list, "semantic")
    add_results(keyword_results, "keyword")

    ranked_results = sorted(
        combined.values(),
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked_results[:n_results]
