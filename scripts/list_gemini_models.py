from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

print("Available Gemini models:\n")

for m in client.models.list():
    print(f"Model: {m.name}")
    print(f"  Supported methods: {m.supported_generation_methods}")
    print("-" * 40)
