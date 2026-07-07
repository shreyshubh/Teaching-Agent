from langchain_core.prompts import ChatPromptTemplate
from agents.models import gemini_llm
from langchain_core.messages import AIMessage

prompt = ChatPromptTemplate.from_template(
"""You are an expert tutor grading a student's quiz submission.

Below is the quiz that was generated:
{quiz}

Here is the student's response containing their answers:
{student_answers}

Analyze the student's answers against the quiz and correct answers.
Provide:
1. A summary of correct and incorrect answers (e.g., Question 1: Correct, Question 2: Incorrect, etc.).
2. The final score (e.g., Score: 4/5).
3. For any incorrect answers, briefly explain why the correct answer is right and why the student's choice was incorrect, in a supportive and educational tone.
"""
)

def grade_quiz(student_answers: str, chat_history: list = None):
    if chat_history is None:
        chat_history = []
        
    # Find the most recent quiz in the chat history
    quiz_content = None
    for message in reversed(chat_history):
        if isinstance(message, AIMessage):
            # A simple heuristic: check if it looks like a quiz (e.g., multiple choice questions)
            content = message.content
            if "Correct Answer" in content or ("A" in content and "B" in content and "C" in content and "D" in content):
                quiz_content = content
                break
                
    if not quiz_content:
        return "I couldn't find a generated quiz in our chat history to grade. Please ask me to generate a quiz first!"

    chain = prompt | gemini_llm
    response = chain.invoke({
        "quiz": quiz_content,
        "student_answers": student_answers
    })
    
    return response.content
