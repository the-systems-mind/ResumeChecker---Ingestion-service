from google import genai
from app.core.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY) #

def generate_embedding(text: str):

    print("Generating Embedding...")

    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text
    )

    return response.embeddings[0].values #