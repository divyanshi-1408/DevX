
from embeddings import generate_embedding

email_text = """
Subject: CNC Machine Procurement

Vendor B meets all mandatory specifications
and offers delivery within eight weeks.
"""

vector = generate_embedding(email_text)

print("Embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])
