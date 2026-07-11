# import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from src.config import LLM_MODEL, TEMPERATURE


load_dotenv()


def get_llm():
    """
    Load the Groq LLM.
    """

    llm = ChatGroq(
        model=LLM_MODEL,
        temperature=TEMPERATURE
    )

    print("Groq LLM loaded successfully.")

    return llm


if __name__ == "__main__":

    llm = get_llm()

    response = llm.invoke(
        "Say hello in one sentence."
    )

    print("\nResponse:\n")

    print(response.content)