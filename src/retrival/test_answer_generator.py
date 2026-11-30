
import sys

sys.path.insert(0, "src/retrival")

from answer_generator import generate_answer


test_queries = [
    {
        "query": "What was the final procurement decision?",
        "thread_id": "THR-001"
    },
    {
        "query": "What is the approved procurement amount?",
        "thread_id": "THR-001"
    },
    {
        "query": "Has the purchase order been sent?",
        "thread_id": "THR-001"
    }
]

for test in test_queries:

    print("\n" + "=" * 60)
    print("QUERY:", test["query"])
    print("=" * 60)

    answer = generate_answer(
        test["query"],
        thread_id=test["thread_id"]
    )

    print(answer)
