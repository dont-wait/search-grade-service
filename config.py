from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client import models
import google.generativeai as genai
import os

# Load environment variables
# Config
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_embedding_model = "models/embedding-001"

qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")
qdrant_collection = "student_scores"

# Init client

genai.configure(api_key=gemini_api_key)

qdrant_client = QdrantClient(
    url=qdrant_url,
    api_key=qdrant_api_key
)



