from langchain_groq import ChatGroq
from config import *
import os 
from pathlib import Path

env_path = Path(__file__).resolve().parent
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=GROQ_API_KEY
)