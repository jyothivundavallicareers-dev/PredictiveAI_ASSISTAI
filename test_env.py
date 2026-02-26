import os
from dotenv import load_dotenv

# 1. Load the .env file
load_dotenv()

# 2. Try to fetch the key
api_key = os.getenv("GEMINI_API_KEY")

print("--- Environment Check ---")
if api_key:
    # We print only the first 4 and last 4 characters for safety
    print(f"✅ SUCCESS: Found GEMINI_API_KEY")
    print(f"Key starts with: {api_key[:4]}...")
    print(f"Key ends with:   ...{api_key[-4:]}")
else:
    print("❌ ERROR: GEMINI_API_KEY not found.")
    print("\nTroubleshooting tips:")
    print("1. Ensure your file is named exactly '.env' (no .txt at the end)")
    print("2. Ensure the file contains: GEMINI_API_KEY=your_key_here")
    print(f"3. Current working directory: {os.getcwd()}")