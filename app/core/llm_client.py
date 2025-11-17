import google.generativeai as genai
from app.core.config import settings

def get_gemini_client():
    """
    Initialize and return Gemini client with API key.
    """
    genai.configure(api_key=settings.GEMINI_API_KEY)
    return genai
