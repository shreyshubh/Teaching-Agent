from graph.state import GraphState

def supervisor(state: GraphState):

    question = state["question"].lower()

    grade_keywords = [
        "grade",
        "submit",
        "my answers",
        "evaluate",
        "evaluation",
        "score"
    ]

    if any(
        word in question
        for word in grade_keywords
    ):
        return {
            "route": "grading"
        }

    quiz_keywords = [
        "quiz",
        "mcq",
        "test",
        "questions"
    ]

    if any(
        word in question
        for word in quiz_keywords
    ):

        return {
            "route": "quiz"
        }

    return {
        "route": "teacher"
    }
    