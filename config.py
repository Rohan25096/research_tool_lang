import os
from dotenv import load_dotenv

load_dotenv()

def get_google_api_key() -> str:
    """Fetch Google API key from environment."""
    api_key = os.getenv("GOOGLE_API_KEY") 
    return api_key
