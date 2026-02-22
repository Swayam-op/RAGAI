# config.py

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Fetch OpenAI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# Directory where markdown files are stored
DATA_PATH = "data"

# Directory where Chroma DB will persist vectors
CHROMA_PATH = "chroma_db"