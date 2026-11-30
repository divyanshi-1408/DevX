
import sys

sys.path.insert(0, "src/retrival")

from embeddings import generate_embedding
from vector_store import store_email

email_text = """
Subject: CNC Machine Procurement

Vendor B meets all mandatory specifications
and offers delivery within eight weeks.
"""

# Generate embedding
vector = generate_embedding(email_text)

# Store email in ChromaDB
store_email("E001", email_text, vector)

print("Test completed successfully!")
