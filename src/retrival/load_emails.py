
import pandas as pd

from embeddings import generate_embedding
from vector_store import store_email

# Read emails from CSV
df = pd.read_csv("data/emails.csv")

print("Total emails found:", len(df))

# Process each email
for index, row in df.iterrows():

    email_text = f"""
    Subject: {row['subject']}

    Sender: {row['sender']}

    Date: {row['timestamp']}

    Email Content:
    {row['body']}
    """

    # Create metadata
    metadata = {
        "thread_id": str(row["thread_id"]),
        "sender": str(row["sender"]),
        "subject": str(row["subject"]),
        "timestamp": str(row["timestamp"])
    }

    # Generate embedding
    vector = generate_embedding(email_text)

    # Store email with metadata
    store_email(
        row["email_id"],
        email_text,
        vector,
        metadata
    )

print("All emails stored with metadata successfully!")
