import os
import json
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Initialize client using your new key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def call_groq_json(prompt, model="llama-3.3-70b-versatile", temperature=0.0):
    t0 = time.time()
    try:
        completion = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            # JSON mode is vital for the pipeline to work
            response_format={"type": "json_object"}
        )
        
        content = completion.choices[0].message.content
        data = json.loads(content)
        
        # Metadata for your CSV
        data["latency_ms"] = int((time.time() - t0) * 1000)
        data["provider"] = f"groq-{model}"
        return data
        
    except Exception as e:
        print(f"❌ Groq API Error: {e}")
        return {
            "category": "N/A", 
            "priority": "N/A", 
            "assigned_team": "N/A", 
            "confidence": 0, 
            "latency_ms": 0
        }