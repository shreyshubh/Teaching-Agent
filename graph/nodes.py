from graph.state import GraphState
from agents.teacher_agent import ask_teacher
from agents.quiz_agent import generate_quiz
from agents.grading_agent import grade_quiz
from langchain_core.messages import HumanMessage, AIMessage


def teacher_node(state: GraphState):

    chat_history = state.get("chat_history") or []

    answer = ask_teacher(
        state["question"],
        chat_history=chat_history
    )

    new_history = list(chat_history)
    new_history.append(HumanMessage(content=state["question"]))
    new_history.append(AIMessage(content=answer))

    return {
        "answer": answer,
        "chat_history": new_history
    }


def quiz_node(state: GraphState):

    chat_history = state.get("chat_history") or []

    answer = generate_quiz(
        state["question"]
    )

    new_history = list(chat_history)
    new_history.append(HumanMessage(content=state["question"]))
    new_history.append(AIMessage(content=answer))

    return {
        "answer": answer,
        "chat_history": new_history
    }


def grading_node(state: GraphState):

    chat_history = state.get("chat_history") or []

    answer = grade_quiz(
        state["question"],
        chat_history=chat_history
    )

    new_history = list(chat_history)
    new_history.append(HumanMessage(content=state["question"]))
    new_history.append(AIMessage(content=answer))

    return {
        "answer": answer,
        "chat_history": new_history
    }