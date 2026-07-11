# Now we'll convert every chunk into a vector (embedding).
# This is the foundation of semantic search in a RAG system.
from langchain_huggingface import HuggingFaceEmbeddings

from src.config import EMBEDDING_MODEL


def get_embedding_model():

    embedding_model = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    print("Embedding model loaded successfully.")

    return embedding_model


if __name__ == "__main__":

    embedding = get_embedding_model()

    vector = embedding.embed_query(
        "How many leaves are allowed?"
    )

    print(f"\nDimension : {len(vector)}")