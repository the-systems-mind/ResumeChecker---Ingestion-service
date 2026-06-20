import os 

from dotenv import load_dotenv  # 

load_dotenv() 

class Settings: #1
    # Gemini API Key 
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") 

    # Adzuna Credentials
    ADZUNA_API_KEY = os.getenv("ADZUNA_API_KEY")
    ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID")

settings = Settings() 