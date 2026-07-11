from src.splitter import split_documents
from src.embeddings import get_embedding_model

from langchain_chroma import Chroma

from src.config import VECTOR_DB_DIR


def create_vector_store():
    """
    Create and save Chroma Vector Database.
    """

    print("Loading documents...")

    chunks = split_documents()

    print(f"Loaded {len(chunks)} chunks.")

    embedding_model = get_embedding_model()

    print("Creating Vector Database...")

    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=VECTOR_DB_DIR
    )

    print("\nVector Database created successfully!")

    return vector_db


if __name__ == "__main__":

    create_vector_store()