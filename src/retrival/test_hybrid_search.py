
import sys
sys.path.insert(0, "src/retrival")

from hybrid_search import hybrid_search

query = "Which vendor meets all technical specifications?"

results = hybrid_search(query)

print("Hybrid Search Results:\n")

for result in results:
    print("Email ID:", result["email_id"])
    print("Subject:", result["metadata"]["subject"])
    print("Combined Score:", result["score"])
    print("Content:", result["document"])
    print("-" * 50)
