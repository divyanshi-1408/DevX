
import sys

sys.path.insert(0, "src/retrival")

from search import search_emails

query = "Which vendor meets all technical specifications?"

results = search_emails(query)

documents = results["documents"][0]
email_ids = results["ids"][0]
metadatas = results["metadatas"][0]

print("\nSEARCH RESULTS:\n")

for i in range(len(documents)):

    print(f"Result {i+1}")
    print("Email ID:", email_ids[i])
    print("Sender:", metadatas[i]["sender"])
    print("Subject:", metadatas[i]["subject"])
    print("Date:", metadatas[i]["timestamp"])
    print("Thread ID:", metadatas[i]["thread_id"])
    print("Email Content:", documents[i])

    print("-" * 60)
