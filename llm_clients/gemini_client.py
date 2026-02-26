import os
import json
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

# ✅ Load variables from .env
load_dotenv()

# Fetch the key
API_KEY = os.getenv("GEMINI_API_KEY")

# Check if it's actually there before building the client
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found! Check your .env file.")

client = genai.Client(
    api_key=API_KEY,
    
)



# ✅ FIX: Switching to gemini-3-flash-preview and adding a longer backoff
@retry(
    stop=stop_after_attempt(5), 
    wait=wait_exponential(multiplier=10, min=20, max=120), # Wait 20s, then 40s, then 80s...
    retry=retry_if_exception_type(ClientError),
    reraise=True
)
def call_gemini_json(prompt, model="gemini-3-flash-preview", temperature=0.0):
    t0 = time.time()
    
    resp = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=temperature)
    )
    
    latency = int((time.time() - t0) * 1000)
    raw_text = resp.text.strip()
    
    # Clean JSON markdown blocks
    if "```" in raw_text:
        parts = raw_text.split("```")
        raw_text = parts[1].replace("json", "").strip()
            
    return {
        **json.loads(raw_text), 
        "latency_ms": latency, 
        "provider": "gemini-lite"
    }