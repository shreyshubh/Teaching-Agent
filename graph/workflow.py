from langgraph.graph import StateGraph
from langgraph.graph import END
from langgraph.checkpoint.memory import MemorySaver
from graph.state import GraphState

from graph.supervisor import supervisor

from graph.nodes import (
    teacher_node,
    quiz_node,
    grading_node
)

memory = MemorySaver()

workflow = StateGraph(GraphState)
workflow.add_node(
    "supervisor",
    supervisor
)

workflow.add_node(
    "teacher",
    teacher_node
)

workflow.add_node(
    "quiz",
    quiz_node
)

workflow.add_node(
    "grading",
    grading_node
)

workflow.set_entry_point(
    "supervisor"
)
workflow.add_conditional_edges(
    "supervisor",

    lambda state: state["route"],

    {
        "teacher": "teacher",
        "quiz": "quiz",
        "grading": "grading"
    }
)

workflow.add_edge(
    "teacher",
    END
)

workflow.add_edge(
    "quiz",
    END
)

workflow.add_edge(
    "grading",
    END
)
app = workflow.compile(
    checkpointer=memory
)