import sys
from pathlib import Path
from graph.workflow import app
from rag.ingest import ingest_pdf

def check_vector_database():
    db_path = Path("database/chroma_db")
    if not db_path.exists() or not any(db_path.iterdir()):
        print("Vector database empty or not found. Ingesting uploads/ml_notes.pdf...")
        try:
            ingest_pdf("uploads/ml_notes.pdf")
            print("Ingestion complete successfully.")
        except Exception as e:
            print(f"Warning during ingestion: {e}")

def main():
    check_vector_database()
    
    session_id = "terminal-session"
    print("\nAI Teaching Assistant loaded. Type 'exit' or 'quit' to end the session.")
    
    while True:
        try:
            question = input("\nUser: ").strip()
            if not question:
                continue
            if question.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
                
            print("Thinking...")
            result = app.invoke(
                {"question": question},
                config={"configurable": {"thread_id": session_id}}
            )
            print("\nAssistant:", result["answer"])
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print("\nError:", e)

if __name__ == "__main__":
    main()
