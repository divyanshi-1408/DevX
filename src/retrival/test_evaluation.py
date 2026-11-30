

import sys
import pandas as pd

sys.path.insert(0, "src/retrival")

from hybrid_search import hybrid_search
from reranker import rerank_results

from evaluation import (
    calculate_precision,
    calculate_recall,
    calculate_f1,
    calculate_precision_at_k,
    calculate_recall_at_k
)

# Read evaluation dataset
df = pd.read_csv("data/evaluation_cases.csv")

total_precision = 0
total_recall = 0
total_f1 = 0

total_precision_at_3 = 0
total_recall_at_3 = 0

print("\n===== THREAD-WISE EVALUATION WITH RERANKER =====\n")

for _, row in df.iterrows():

    query = str(row["evaluation_task"])
    thread_id = str(row["thread_id"])

    relevant_ids = [
        email_id.strip()
        for email_id in str(row["gold_source_email_ids"]).split(";")
    ]

    # Step 1: Hybrid Search
    results = hybrid_search(
        query,
        n_results=10,
        thread_id=thread_id
    )

    # Step 2: Reranking
    results = rerank_results(
        query,
        results,
        n_results=10
    )

    # Step 3: Get retrieved email IDs
    retrieved_ids = [
        result["email_id"]
        for result in results
    ]

    # Step 4: Calculate normal metrics
    precision = calculate_precision(
        retrieved_ids, relevant_ids
    )

    recall = calculate_recall(
        retrieved_ids, relevant_ids
    )

    f1 = calculate_f1(precision, recall)

    # Step 5: Calculate top-3 metrics
    precision_at_3 = calculate_precision_at_k(
        retrieved_ids, relevant_ids, k=3
    )

    recall_at_3 = calculate_recall_at_k(
        retrieved_ids, relevant_ids, k=3
    )

    # Step 6: Add to totals
    total_precision += precision
    total_recall += recall
    total_f1 += f1

    total_precision_at_3 += precision_at_3
    total_recall_at_3 += recall_at_3

    # Step 7: Display case results
    print("Case:", row["case_id"])
    print("Thread:", thread_id)
    print("Expected IDs:", relevant_ids)
    print("Retrieved IDs:", retrieved_ids)

    print(f"Precision: {precision:.2f}")
    print(f"Recall: {recall:.2f}")
    print(f"F1 Score: {f1:.2f}")

    print(f"Precision@3: {precision_at_3:.2f}")
    print(f"Recall@3: {recall_at_3:.2f}")

    print("-" * 50)


# Step 8: Calculate overall averages
total_cases = len(df)

print("\n===== OVERALL PERFORMANCE =====")

print(f"Average Precision: {total_precision / total_cases:.2f}")
print(f"Average Recall: {total_recall / total_cases:.2f}")
print(f"Average F1 Score: {total_f1 / total_cases:.2f}")

print("\n===== TOP-3 PERFORMANCE =====")

print(
    f"Average Precision@3: "
    f"{total_precision_at_3 / total_cases:.2f}"
)

print(
    f"Average Recall@3: "
    f"{total_recall_at_3 / total_cases:.2f}"
)
