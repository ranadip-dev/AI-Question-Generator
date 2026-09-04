"""
Configuration module for AI Question Generator.

Loads environment variables and provides application-wide constants.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Groq API Configuration ---
GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL: str = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# --- Application Constants ---
MAX_QUESTIONS: int = 50
MIN_QUESTIONS: int = 1
MAX_RETRIES: int = 3

# --- Difficulty Options ---
DIFFICULTIES: list[str] = ["Easy", "Medium", "Hard"]

# --- Question Types ---
QUESTION_TYPES: list[str] = ["mcq", "short", "mixed"]

# --- Output Directory ---
OUTPUT_DIR: str = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def validate_api_key() -> bool:
    """Check if the Groq API key is configured.

    Returns:
        True if the key is set, False otherwise.
    """
    if not GROQ_API_KEY or GROQ_API_KEY == "your_groq_api_key_here":
        return False
    return True
