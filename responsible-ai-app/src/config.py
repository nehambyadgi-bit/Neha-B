"""Central configuration and mode detection.

Reads settings from environment variables (loaded from a .env file if present).
If no API key is found, the app runs in a safe OFFLINE demo mode so students can
run everything without any account or key.
"""
import os

try:
    from dotenv import load_dotenv
    load_dotenv()  # loads variables from a .env file if it exists
except Exception:
    # python-dotenv not installed yet — environment variables still work.
    pass

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini").strip()

# The app is "online" only if a non-empty key is configured.
IS_ONLINE = bool(OPENAI_API_KEY)

# Limits (a simple, sensible guardrail)
MAX_INPUT_CHARS = 1000


def mode_label() -> str:
    """Human-friendly description of the current mode."""
    return "ONLINE (real AI model)" if IS_ONLINE else "OFFLINE demo (no API key)"
