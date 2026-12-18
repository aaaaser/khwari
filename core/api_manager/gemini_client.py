
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEYS = {
    "jinggatech": os.getenv("GEMINI_API_KEY_JINGGATECH"),
    "personal": os.getenv("GEMINI_API_KEY_PERSONAL"),
    "creaji": os.getenv("GEMINI_API_KEY_CREAJI"),
}


def get_gemini_client(department):
    api_key = API_KEYS.get(department.lower())

    if not api_key:
        raise ValueError(
            f"API key divisi {department} belum tersedia."
        )

    return genai.Client(api_key=api_key)
