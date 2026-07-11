# LLMs cannot efficiently process entire PDFs at once.
# We split documents into smaller chunks so they can be embedded and retrieved accurately.

from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.loader import load_documents
from src.config import CHUNK_SIZE, CHUNK_OVERLAP


def split_documents():
    """
    Load documents and split them into chunks.
    """

    documents = load_documents()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = splitter.split_documents(documents)

    print(f"\nTotal Chunks: {len(chunks)}")

    return chunks


if __name__ == "__main__":

    chunks = split_documents()

    print(chunks[0].page_content)

    print("\nMetadata:\n")

    print(chunks[0].metadata)