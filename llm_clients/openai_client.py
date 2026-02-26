print("Loading OpenAI Client")

from dotenv import load_dotenv
from openai import OpenAI
import os, json, time


# IMPORTANT: load .env BEFORE reading the key
load_dotenv(dotenv_path=".env")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY not found. Check .env loading.")
    
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

def call_openai_json(prompt, model="gpt-4.1-mini", temperature=0.0):
    t0 = time.time()
    resp = client.responses.create(
        model=model,
        input=prompt,
        temperature=temperature
    )
    latency = int((time.time() - t0) * 1000)

    try:
        out = json.loads(resp.output_text)
    except Exception:
        return {"_error": "NON_JSON", "_raw": resp.output_text}

    out["latency_ms"] = latency
    out["provider"] = "openai"
    return out

# Direct test
if __name__ == "__main__":
    print(call_openai_json("Return JSON with key status and value ok"))