from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")
groq_api_key = os.getenv("GROQ_API_KEY")

gemini_llm=ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    google_api_key = google_api_key,
    temperature = 0
)
groq_llm = ChatGroq (
    model = "llama-3.3-70b-versatile",
    api_key = groq_api_key,
    temperature = 0
)

