
import re

from hybrid_search import hybrid_search
from reranker import rerank_results


def generate_answer(query, thread_id=None):

    # Step 1: Search emails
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
        return (
            "### 💡 Short Answer\n\n"
            "No relevant information found in stored emails."
        )

    # Step 3: Relevant email details
    answer = "### 📩 Relevant Emails\n\n"

    for result in final_results:
        metadata = result["metadata"]

        answer += (
            f"**Email ID:** {result['email_id']}\n\n"
            f"**Thread ID:** {metadata.get('thread_id', 'N/A')}\n\n"
            f"**Sender:** {metadata.get('sender', 'N/A')}\n\n"
            f"**Subject:** {metadata.get('subject', 'N/A')}\n\n"
            f"**Date:** {metadata.get('timestamp', 'N/A')}\n\n"
            f"**Content:**\n{result['document']}\n\n"
            "---\n\n"
        )

    # Step 4: Decision summary
    answer += (
        "### 📋 Decision Summary\n\n"
        "Review the relevant emails above for decisions, "
        "approvals and pending actions.\n\n"
    )

    # Step 5: Sources
    answer += "### 📚 Sources\n\n"

    for result in final_results:
        metadata = result["metadata"]

        answer += (
            f"- **{result['email_id']}** | "
            f"{metadata.get('subject', 'N/A')} | "
            f"{metadata.get('sender', 'N/A')} | "
            f"{metadata.get('timestamp', 'N/A')}\n"
        )

    # Step 6: Prepare query keywords
    query_words = set(
        re.findall(r"\b\w+\b", query.lower())
    )

    stop_words = {
        "when", "what", "where", "which", "who",
        "how", "does", "do", "is", "are", "the",
        "a", "an", "on", "in", "to", "of", "for",
        "and", "my", "me", "please", "tell", "sent"
    }

    query_words -= stop_words

    # Step 7: Find the best matching sentence
    best_sentence = ""
    best_score = 0

    for result in final_results:

        document = result["document"]

        if "Email Content:" in document:
            document = document.split(
                "Email Content:", 1
            )[1]

        sentences = re.split(
            r"(?<=[.!?])\s+|\n+",
            document
        )

        for sentence in sentences:

            sentence = sentence.strip()

            if not sentence:
                continue

            sentence_words = set(
                re.findall(r"\b\w+\b", sentence.lower())
            )

            score = len(
                query_words.intersection(sentence_words)
            )

            if score > best_score:
                best_score = score
                best_sentence = sentence

    # Step 8: Handle sender-related questions
    query_lower = query.lower()

    if (
        "who" in query_lower
        and any(word in query_lower for word in ["sent", "sender"])
    ):

        for result in final_results:

            metadata = result["metadata"]
            subject = metadata.get("subject", "").lower()

            if (
                "assignment" in query_lower
                and "assignment" in subject
            ):
                best_sentence = (
                    "The assignment submission email was sent by "
                    f"{metadata.get('sender', 'Unknown sender')}."
                )
                best_score = 10
                break

    # Step 9: Final short answer
    answer += "\n\n### 💡 Short Answer\n\n"

    if best_sentence and best_score >= 2:
        answer += best_sentence
    else:
        answer += (
            "This information is not available "
            "in the stored emails."
        )

    return answer
