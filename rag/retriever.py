from langchain_chroma import Chroma

from rag.embeddings import embeddings


def get_retriever():

    vectordb = Chroma(
        persist_directory="database/chroma_db",
        embedding_function=embeddings
    )

    retriever = vectordb.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3}
    )

    return retriever