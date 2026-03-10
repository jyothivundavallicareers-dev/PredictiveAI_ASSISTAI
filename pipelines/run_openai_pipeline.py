# pipelines/run_openai_pipeline.py

import os
import pandas as pd

from llm_clients.openai_client import call_openai_json
from prompts.prompt_builder import build_prompt


def run_openai_pipeline(
    input_csv=os.path.join("synthetic", "assistai_tickets_v1_baseline.csv"),
    output_csv="data/openai_predictions_v1.csv",
    fewshot=True,
    limit=None
):
    print("Running OpenAI pipeline...")

    # Load input data
    df = pd.read_csv(input_csv)

    if limit:
        df = df.head(limit)

    results = []

    for _, r in df.iterrows():
        ticket = r.to_dict()
        prompt = build_prompt(ticket, fewshot=fewshot)

        out = call_openai_json(prompt)

        results.append({
            "ticket_id": ticket["ticket_id"],
            "category": out.get("category"),
            "priority": out.get("priority"),
            "assigned_team": out.get("assigned_team"),
            "summary": out.get("summary"),
            "suggested_actions": out.get("suggested_actions"),
            "confidence": out.get("confidence"),
            "latency_ms": out.get("latency_ms"),
            "provider": out.get("provider")
        })

    out_df = pd.DataFrame(results)

    # Ensure output folder exists
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)

    # Save predictions
    out_df.to_csv(output_csv, index=False)

    print(f"OpenAI predictions written to: {output_csv}")
    print(f"Rows processed: {len(out_df)}")
