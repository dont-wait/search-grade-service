import google.generativeai as genai
from config import gemini_embedding_model

def get_embedding(text: str):
    result = genai.embed_content(
        model=gemini_embedding_model,
        content=text
    )
    return result["embedding"]