import os
import time
from llm_clients.gemini_client import call_gemini_json

def check_quota():
    print("🔍 Testing Gemini API Quota Status...")
    test_ticket = {
        "ticket_id": "DEBUG-001",
        "subject": "Quota Test",
        "description": "Just testing if the API is awake.",
        "channel": "Web",
        "customer_type": "Free"
    }
    
    try:
        # We use the 'lite' model for the best chance of success
        response = call_gemini_json("Return a JSON with the word 'ready'", model="gemini-2.0-flash-lite")
        print("✅ SUCCESS: API is responding. You can now run your pipeline!")
        return True
    except Exception as e:
        if "429" in str(e):
            print("❌ STILL LOCKED: Your API key is still in cool-down.")
            print("👉 ACTION: Close your terminal and wait 10 minutes.")
        else:
            print(f"❓ OTHER ERROR: {str(e)}")
        return False

if __name__ == "__main__":
    check_quota()