import os
import sys

def check():
    paths = [
        "llm_clients/__init__.py",
        "llm_clients/groq_client.py",
        "pipelines/__init__.py",
        "pipelines/run_groq_pipeline.py",
        "prompts/prompt_builder.py",
        "assistai_tickets_v1_baseline.csv"
    ]
    
    print("🔍 Checking environment setup...")
    for p in paths:
        exists = "✅" if os.path.exists(p) else "❌"
        print(f"{exists} {p}")
    
    try:
        from llm_clients.groq_client import call_groq_json
        print("✅ Import Successful: call_groq_json")
    except Exception as e:
        print(f"❌ Import Failed: {e}")

if __name__ == "__main__":
    check()