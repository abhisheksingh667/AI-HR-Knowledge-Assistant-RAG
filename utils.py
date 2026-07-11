import os
import shutil

from src.vectorstore import create_vector_store


def save_uploaded_file(uploaded_file):
    """
    Save uploaded PDF to the data folder.
    """

    data_folder = "data"

    os.makedirs(data_folder, exist_ok=True)

    file_path = os.path.join(data_folder, uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path


def rebuild_vector_database():
    """
    Rebuild the vector database after uploading new PDFs.
    """

    if os.path.exists("vectordb"):
        shutil.rmtree("vectordb")

    create_vector_store()