import os
from dotenv import load_dotenv, find_dotenv
from itertools import cycle

# 1. Load environment variables from .env file
load_dotenv(find_dotenv(), override=True)

# 2. Retrieve API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Please check your .env file.")

# 3. Global Constants
DB_NAME = "shop.db"
LOG_FILE = "nl2sql_logs.json"

# 4. Model Configuration with Auto-Fallback
# Prioritized list of models to use. 
# If one is exhausted, the code can switch to the next.
AVAILABLE_MODELS = [
    # "gemini-3-pro-preview",
    "gemini-3-flash-preview"
    # "gemini-3.0-flash",
    # "gemini-2.5-pro",
    # "gemini-2.5-flash",
    # "gemini-2.5-flash-lite",
    # "gemini-2.0-flash"
]

# Iterator to manage model selection
_model_cycler = cycle(AVAILABLE_MODELS)

# Set the initial model
MODEL_NAME = next(_model_cycler)

def get_next_model():
    """
    Updates global MODEL_NAME to the next model in the list and returns it.
    Useful for handling ResourceExhausted errors by rotating models.
    """
    global MODEL_NAME
    MODEL_NAME = next(_model_cycler)
    return MODEL_NAME