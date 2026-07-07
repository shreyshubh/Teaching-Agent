from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from agents.models import gemini_llm

from rag.retriever import get_retriever

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert teaching assistant.

Use the provided context to answer the student's question.

If the answer is found in the notes:
- Explain clearly
- Use simple language
- Give examples where possible

Context:
{context}"""),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])


def ask_teacher(question: str, chat_history: list = None):

    if chat_history is None:
        chat_history = []

    retriever = get_retriever()

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    chain = prompt | gemini_llm

    response = chain.invoke(
        {
            "context": context,
            "chat_history": chat_history,
            "question": question
        }
    )

    return response.content