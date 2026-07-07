from rag.retriever import get_retriever

retriever = get_retriever()

docs = retriever.invoke(
    "What is gradient descent?"
)

for i, doc in enumerate(docs, start=1):

    print(f"\n--- Chunk {i} ---\n")

    print(doc.page_content[:360])