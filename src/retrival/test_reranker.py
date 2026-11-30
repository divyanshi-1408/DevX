
import sys
sys.path.insert(0, "src/retrival")

from hybrid_search import hybrid_search
from reranker import rerank_results

query = "Which vendor meets all technical specifications?"

# Get hybrid search results
results = hybrid_search(query, n_results=10)

# Rerank results
final_results = rerank_results(query, results, n_results=3)

print("Reranked Search Results:\n")

for result in final_results:
    print("Email ID:", result["email_id"])
    print("Subject:", result["metadata"]["subject"])
    print("Rerank Score:", result["rerank_score"])
    print("Content:", result["document"])
    print("-" * 50)
