from sentence_transformers import SentenceTransformer

# Load the embedding model from local cache
model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5",
    local_files_only=True
)


def generate_embedding(text):
    """
    Convert input text into a numerical vector.
    """
    embedding = model.encode(text)
    return embedding