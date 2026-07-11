from langchain_chroma import Chroma

from src.embeddings import get_embedding_model

from src.config import VECTOR_DB_DIR, TOP_K_RESULTS


def get_retriever():
    """
    Load the existing Chroma Vector Database
    and return a retriever.
    """

    embedding_model = get_embedding_model()

    vector_db = Chroma(
        persist_directory=VECTOR_DB_DIR,
        embedding_function=embedding_model
    )

    retriever = vector_db.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": TOP_K_RESULTS
        }
    )

    print("Retriever loaded successfully.")

    return retriever


if __name__ == "__main__":

    retriever = get_retriever()

    query = "How many paid leaves are employees entitled to?"

    results = retriever.invoke(query)

    print(f"\nRetrieved {len(results)} documents.\n")

    for i, doc in enumerate(results, start=1):

        print("=" * 70)
        print(f"Document {i}")
        print("=" * 70)

        print(doc.page_content[:500])

        print("\nMetadata:")

        print(doc.metadata)

        print()