from agents.models import groq_llm

from rag.retriever import get_retriever

from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
"""
You are a quiz generator.

Using the context below, create 5 MCQs.

Context:
{context}

Topic:
{topic}

Provide:

Question
A
B
C
D

Correct Answer
"""
)

def generate_quiz(topic: str):

    retriever = get_retriever()

    docs = retriever.invoke(topic)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    chain = prompt | groq_llm

    response = chain.invoke(
        {
            "context": context,
            "topic": topic
        }
    )

    return response.content