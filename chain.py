from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from src.retriever import get_retriever
from src.llm import get_llm


def format_docs(docs):
    """
    Convert retrieved documents into a single text block.
    """

    return "\n\n".join(doc.page_content for doc in docs)


prompt = ChatPromptTemplate.from_template(
    """
You are an AI HR Assistant.

Answer ONLY from the provided context.

If the answer is not present in the context, say:

"I couldn't find that information in the provided HR documents."

Context:
{context}

Question:
{question}

Answer:
"""
)


def get_rag_chain():

    retriever = get_retriever()

    llm = get_llm()

    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain


def get_answer_with_sources(question):

    retriever = get_retriever()

    docs = retriever.invoke(question)

    context = format_docs(docs)

    llm = get_llm()

    response = (
        prompt
        | llm
        | StrOutputParser()
    ).invoke(
        {
            "context": context,
            "question": question
        }
    )

    sources = []

    for doc in docs:

        source = doc.metadata.get("source", "")

        source = source.split("\\")[-1]

        page = doc.metadata.get("page", 0) + 1

        sources.append(f"{source} (Page {page})")

    # Remove duplicates
    sources = list(dict.fromkeys(sources))

    return response, sources


if __name__ == "__main__":

    answer, sources = get_answer_with_sources(
        "How many privilege leaves are employees entitled to?"
    )

    print(answer)

    print("\nSources:")

    for source in sources:
        print(source)