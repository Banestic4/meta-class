import os
from dotenv import load_dotenv

load_dotenv()

class Config:
   # Use the model you specified.
   # Fallback to 'llama-3.3-70b-versatile' if that specific custom ID isn't public.
   MODEL_NAME = "Llama-4-Scout-17B-16E-Instruct-FP8"
   GROQ_API_KEY = os.getenv("GROQ_API_KEY")
   TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
