from graph.workflow import app

result = app.invoke(
    {
        "question":
        "make a test on unsupervised learning"
    },
    config={
        "configurable": {
            "thread_id": "test3-session"
        }
    }
)

print(result["answer"])