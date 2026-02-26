import os

# -------- AUTH --------
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise EnvironmentError("GEMINI_API_KEY is not set")

# -------- MODEL --------
GEMINI_MODEL_ID = "gemini-1.5-flash"

# -------- GENERATION DEFAULTS --------
GEMINI_TEMPERATURE = 0.0
GEMINI_MAX_OUTPUT_TOKENS = 512

# -------- API CONFIG --------
GEMINI_API_VERSION = "v1"
GEMINI_RESPONSE_MIME = "application/json"

# -------- METADATA --------
GEMINI_PROVIDER_NAME = "gemini"
