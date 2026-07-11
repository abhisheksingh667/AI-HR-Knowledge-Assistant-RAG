from langchain_community.document_loaders import PyPDFDirectoryLoader

from src.config import DATA_PATH


def load_documents(data_path: str = DATA_PATH):
    """
    Load all PDF documents from the data directory.
    """

    loader = PyPDFDirectoryLoader(data_path)

    documents = loader.load()

    print(f"Loaded {len(documents)} pages.")

    return documents


if __name__ == "__main__":

    docs = load_documents()

    print("\nFirst Document:\n")

    print(docs[0].page_content[:500])