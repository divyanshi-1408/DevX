
from hybrid_search import hybrid_search
from reranker import rerank_results


def generate_answer(query, thread_id=None):

    # Step 1: Search relevant emails
    results = hybrid_search(
        query,
        n_results=10,
        thread_id=thread_id
    )

    # Step 2: Rerank results
    final_results = rerank_results(
        query,
        results,
        n_results=3
    )

    if not final_results:
        return "No relevant emails found."

    # Step 3: Prepare structured response
    answer = "\n===== OFFICIAL EMAIL INTELLIGENCE =====\n"

    answer += f"\nQUERY: {query}\n"

    answer += "\n===== RELEVANT EMAIL INFORMATION =====\n"

    for result in final_results:

        metadata = result["metadata"]

        answer += "\nEmail ID: " + result["email_id"]
        answer += "\nThread ID: " + metadata["thread_id"]
        answer += "\nSender: " + metadata["sender"]
        answer += "\nSubject: " + metadata["subject"]
        answer += "\nDate: " + metadata["timestamp"]

        answer += "\nContent:\n"
        answer += result["document"]
        answer += "\n" + "-" * 40

    # Step 4: Decision summary
    answer += "\n\n===== DECISION SUMMARY =====\n"

    answer += (
        "\nDecision, approval, amount and pending actions "
        "should be verified from the source emails above."
    )

    # Step 5: Source citations
    answer += "\n\n===== SOURCE CITATIONS =====\n"

    for result in final_results:

        metadata = result["metadata"]

        answer += (
            f"\n[{result['email_id']}] "
            f"{metadata['subject']} | "
            f"{metadata['sender']} | "
            f"{metadata['timestamp']}\n"
        )

    return answer
