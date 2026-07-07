from fastapi import FastAPI

from pydantic import BaseModel

from graph.workflow import app as graph_app



api = FastAPI()
class ChatRequest(BaseModel):

    session_id: str

    question: str
    
@api.post("/chat")
def chat(req: ChatRequest):

    result = graph_app.invoke(

        {
            "question": req.question
        },

        config={
            "configurable": {
                "thread_id": req.session_id
            }
        }
    )

    return {
        "answer": result["answer"]
    }