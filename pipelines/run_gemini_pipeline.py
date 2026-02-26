import os
import pandas as pd
import time
from llm_clients.gemini_client import call_gemini_json
from prompts.prompt_builder import build_prompt

def run_gemini_pipeline(
    input_csv="assistai_tickets_v1_baseline.csv",
    output_csv="data/gemini_predictions_v1.csv",
    fewshot=True,
    limit=None
):
    # 1. Initial Cooldown: Proves to Google you aren't "spamming"
    print("🚀 Initializing Pipeline... Waiting 30s for a clean start...")
    time.sleep(30) 
    
    print("🚀 Starting Gemini Pipeline (Stealth Mode)...")
    
    try:
        df = pd.read_csv(input_csv)
    except FileNotFoundError:
        print(f"❌ Error: Could not find {input_csv}")
        return

    if limit:
        df = df.head(limit)

    results = []

    for index, r in df.iterrows():
        ticket = r.to_dict()
        # Map the CSV field to the prompt's expected field
        ticket['description'] = ticket.get('ticket_text', '')
        
        prompt = build_prompt(ticket, fewshot=fewshot)
        
        # 2. Pre-Request Delay: 20s ensures we stay at ~3 RPM (Ultra Safe)
        if index > 0:
            print(f"⏳ Waiting 20s before next ticket to stay under quota...")
            time.sleep(20)

        print(f"Processing {ticket['ticket_id']}...")
        
        try:
            out = call_gemini_json(prompt)
            print(f"✅ Success: {ticket['ticket_id']}")
            
        except Exception as e:
            # If the API is still blocking us, we catch it here
            print(f"❌ Permanent Failure for {ticket['ticket_id']}: {str(e)}")
            out = {"_error": "FAILED", "_details": str(e)}

        results.append({
            "ticket_id": ticket["ticket_id"],
            "category": out.get("category", "N/A"),
            "priority": out.get("priority", "N/A"),
            "assigned_team": out.get("assigned_team", "N/A"),
            "confidence": out.get("confidence", 0),
            "latency_ms": out.get("latency_ms", 0),
            "provider": out.get("provider", "gemini-3-flash-preview") # Updated tag
        })

    # Save Results
    out_df = pd.DataFrame(results)
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    out_df.to_csv(output_csv, index=False)
    print(f"\n📂 Pipeline complete! Results saved to {output_csv}")