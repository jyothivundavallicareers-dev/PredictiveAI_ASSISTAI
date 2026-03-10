import pandas as pd
import time
import os
# This line must match your folder structure exactly
from llm_clients.groq_client import call_groq_json
from prompts.prompt_builder import build_prompt

def run_groq_pipeline(input_csv=os.path.join("synthetic", "assistai_tickets_v1_baseline.csv"), output_csv="data/groq_predictions_v1.csv", limit=None):
    print("🚀 Starting Groq Pipeline...")
    
    if not os.path.exists(input_csv):
        print(f"❌ Missing input file: {input_csv}")
        return

    df = pd.read_csv(input_csv)
    if limit:
        df = df.head(limit)

    results = []
    for index, r in df.iterrows():
        ticket = r.to_dict()
        # Mapping the text column correctly
        ticket['description'] = ticket.get('ticket_text', '') 
        
        prompt = build_prompt(ticket)
        print(f"[{index+1}/{len(df)}] Processing {ticket['ticket_id']}...")
        
        # Groq is fast; 1.5s is enough to stay safe on Free Tier
        if index > 0:
            time.sleep(1.5) 
            
        out = call_groq_json(prompt)
        
        results.append({
            "ticket_id": ticket["ticket_id"],
            "category": out.get("category", "N/A"),
            "priority": out.get("priority", "N/A"),
            "assigned_team": out.get("assigned_team", "N/A"),
            "summary": out.get("summary", ""),
            "suggested_actions": out.get("suggested_actions", []),
            "confidence": out.get("confidence", 0),
            "latency_ms": out.get("latency_ms", 0),
            "provider": out.get("provider", "groq-llama3")
        })

    os.makedirs('data', exist_ok=True)
    pd.DataFrame(results).to_csv(output_csv, index=False)
    print(f"📂 Pipeline Complete! Results: {output_csv}")