
import sys
sys.path.insert(0, "src/retrival")

from keyword_search import keyword_search

query = "Vendor B technical specifications"

results = keyword_search(query)

print("Keyword Search Results:\n")

for result in results:
    print("Email ID:", result["email_id"])
    print("Subject:", result["metadata"]["subject"])
    print("BM25 Score:", result["score"])
    print("Content:", result["document"])
    print("-" * 50)
