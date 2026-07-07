from typing import TypedDict, List
from langchain_core.messages import BaseMessage


class GraphState(TypedDict):

    question: str

    route: str

    answer: str

    chat_history: List[BaseMessage]
