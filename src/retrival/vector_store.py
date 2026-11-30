
import chromadb

# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create a collection for storing emails
collection = client.get_or_create_collection(
    name="official_emails"
)


def store_email(email_id, email_text, embedding, metadata):
    """
    Store email content, embedding and metadata.
    """

    collection.upsert(
        ids=[str(email_id)],
        documents=[email_text],
        embeddings=[embedding.tolist()],
        metadatas=[metadata]
    )

    print(f"Email {email_id} stored successfully!")
