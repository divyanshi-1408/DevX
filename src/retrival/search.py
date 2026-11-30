
from embeddings import generate_embedding
from vector_store import collection


def search_emails(query, n_results=3, thread_id=None):

    query_embedding = generate_embedding(query)

    search_args = {
        "query_embeddings": [query_embedding.tolist()],
        "n_results": n_results
    }

    # Restrict search to a particular email thread if provided
    if thread_id:
        search_args["where"] = {
            "thread_id": str(thread_id)
        }

    results = collection.query(**search_args)

    return results
