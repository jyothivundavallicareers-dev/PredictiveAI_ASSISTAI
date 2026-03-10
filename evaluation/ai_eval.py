"""
AI-based evaluation module using OpenAI GPT-4 to assess prediction quality.
Evaluates semantic correctness, reasoning, and assigns confidence scores.
"""

import os
import json
import time
from dotenv import load_dotenv

# Load environment variables FIRST
load_dotenv()

from openai import OpenAI

# Initialize OpenAI client AFTER loading .env
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def build_eval_prompt(ticket, ground_truth, prediction):
    """
    Build a prompt for GPT-4 to evaluate prediction quality.
    
    Args:
        ticket: Original ticket data (dict)
        ground_truth: True labels (dict with priority, category, assigned_team)
        prediction: Model's prediction (dict with priority, category, assigned_team, confidence)
    
    Returns:
        Prompt string for GPT-4
    """
    
    prompt = f"""You are an expert AI evaluator for customer support ticket classification.

TASK: Evaluate if the model's prediction is semantically correct based on the ticket content.

---
TICKET DETAILS:
ID: {ticket.get('ticket_id', 'N/A')}
DESCRIPTION: {ticket.get('ticket_text', ticket.get('description', 'N/A'))}
CHANNEL: {ticket.get('channel', 'N/A')}
CUSTOMER TYPE: {ticket.get('customer_type', 'N/A')}

---
GROUND TRUTH (Expected):
- Priority: {ground_truth.get('priority', 'N/A')}
- Category: {ground_truth.get('category', 'N/A')}
- Assigned Team: {ground_truth.get('assigned_team', 'N/A')}

---
MODEL PREDICTION:
- Priority: {prediction.get('priority', 'N/A')}
- Category: {prediction.get('category', 'N/A')}
- Assigned Team: {prediction.get('assigned_team', 'N/A')}
- Summary: {prediction.get('summary', 'N/A')}
- Suggested Actions: {prediction.get('suggested_actions', '[]')}
- Model Confidence: {prediction.get('confidence', 'N/A')}%

---
EVALUATION CRITERIA:

1. **Semantic Correctness**: Does the prediction logically match the ticket content?
   - Priority should match urgency/severity indicated in the ticket
   - Category should match the issue type mentioned
   - Team assignment should be appropriate for the issue

2. **Quality of Reasoning**: How well does the prediction align with the ticket context?
   - Is the prediction reasonable even if it doesn't match ground truth?
   - Could this be a valid alternative classification?

3. **Summary Fidelity**: Is the generated summary accurate, concise, and fact-based?

4. **Action Usefulness**: Are the suggested actions relevant and practical given the issue?

5. **Confidence Calibration**: Does the model's confidence match prediction quality?

---
PROVIDE YOUR EVALUATION IN THIS EXACT JSON FORMAT:

{{
  "semantic_correctness": {{"value": 0-100, "explanation": "brief reason"}},
  "reasoning_quality": {{"value": 0-100, "explanation": "brief reason"}},
  "summary_quality": {{"value": 0-100, "explanation": "brief reason"}},
  "actions_quality": {{"value": 0-100, "explanation": "brief reason"}},
  "matches_ground_truth": true/false,
  "is_reasonable_alternative": true/false,
  "confidence_calibration": {{"value": 0-100, "explanation": "does model's confidence match actual quality?"}},
  "overall_eval_score": 0-100,
  "notes": "any important observations"
}}

Be strict but fair. A prediction that differs from ground truth but is semantically sound should still score well.
"""
    
    return prompt

def evaluate_prediction(ticket, ground_truth, prediction, model="gpt-4o", temperature=0.5):
    """
    Use GPT-4o to evaluate a single prediction.
    
    Args:
        ticket: Original ticket data
        ground_truth: True labels
        prediction: Model prediction
        model: OpenAI model to use
        temperature: Model temperature (0.5 for consistency)
    
    Returns:
        Dict with evaluation results
    """
    
    try:
        prompt = build_eval_prompt(ticket, ground_truth, prediction)
        
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert evaluator of customer support AI predictions. Provide honest, structured evaluations in JSON format."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=temperature,
            max_tokens=500
        )
        
        # Extract JSON from response
        content = response.choices[0].message.content
        
        # Clean up content: remove markdown fences and extraneous text
        cleaned = content.strip()
        if cleaned.startswith("```"):
            parts = cleaned.split("\n")
            if len(parts) > 1:
                # strip first fence line
                parts = parts[1:]
            # strip trailing fence if present
            if parts and parts[-1].strip().startswith("```"):
                parts = parts[:-1]
            cleaned = "\n".join(parts).strip()
        # isolate JSON object between first '{' and last '}'
        start = cleaned.find('{')
        end = cleaned.rfind('}')
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start:end+1]
        try:
            eval_result = json.loads(cleaned)
        except json.JSONDecodeError:
            eval_result = {
                "semantic_correctness": {"value": 0, "explanation": "Failed to parse response"},
                "reasoning_quality": {"value": 0, "explanation": "Failed to parse response"},
                "matches_ground_truth": False,
                "is_reasonable_alternative": False,
                "confidence_calibration": {"value": 0, "explanation": "Failed to parse response"},
                "overall_eval_score": 0,
                "notes": f"Raw response: {content[:300]}"
            }
        
        return {
            "status": "success",
            "eval": eval_result,
            "ticket_id": ticket.get("ticket_id", "N/A")
        }
        
    except Exception as e:
        print(f"❌ AI Eval error for {ticket.get('ticket_id', 'N/A')}: {e}")
        return {
            "status": "error",
            "error": str(e),
            "ticket_id": ticket.get("ticket_id", "N/A"),
            "eval": None
        }

def run_ai_evals(df_tickets, df_true, df_pred, output_csv="data/ai_evals_v1.csv", sample_size=None, delay=1.0):
    """
    Run AI evaluations on a batch of predictions.
    
    Args:
        df_tickets: Original ticket data
        df_true: Ground truth labels 
        df_pred: Model predictions
        output_csv: Where to save evaluation results
        sample_size: Limit number of evaluations (None = all)
        delay: Delay between API calls in seconds
    
    Returns:
        DataFrame with evaluation results
    """
    
    import pandas as pd
    
    # Simple merge: tickets + true labels + predictions
    merged = df_tickets.copy()
    
    # Add ground truth labels (only the columns that exist)
    true_cols = ["ticket_id", "category_true", "priority_true"]
    true_labels = df_true[true_cols].drop_duplicates(subset=["ticket_id"])
    merged = merged.merge(true_labels, on="ticket_id", how="left")
    
    # Add predictions (rename to avoid conflicts); include summary/actions
    pred_cols = df_pred[["ticket_id", "category", "priority", "assigned_team", "confidence", "summary", "suggested_actions"]].copy()
    pred_cols.columns = [
        "ticket_id", "pred_category", "pred_priority", "pred_assigned_team",
        "pred_confidence", "pred_summary", "pred_suggested_actions"
    ]
    merged = merged.merge(pred_cols, on="ticket_id", how="left")
    
    if sample_size:
        merged = merged.head(sample_size)
    
    results = []
    
    for idx, row in merged.iterrows():
        ticket = {
            "ticket_id": row.get("ticket_id"),
            "ticket_text": row.get("ticket_text"),
            "description": row.get("ticket_text"),
            "channel": row.get("channel"),
            "customer_type": row.get("customer_type")
        }
        
        # Ground truth labels
        ground_truth = {
            "priority": row.get("priority_true"),
            "category": row.get("category_true"),
            "assigned_team": row.get("pred_assigned_team")  # from predictions (used as reference)
        }
        
        # Predictions
        prediction = {
            "priority": row.get("pred_priority"),
            "category": row.get("pred_category"),
            "assigned_team": row.get("pred_assigned_team"),
            "summary": row.get("pred_summary"),
            "suggested_actions": row.get("pred_suggested_actions"),
            "confidence": row.get("pred_confidence")
        }
        
        print(f"[{idx+1}/{len(merged)}] Evaluating {ticket['ticket_id']}...")
        
        eval_result = evaluate_prediction(ticket, ground_truth, prediction)
        
        if eval_result["status"] == "success":
            eval_data = eval_result["eval"]
            results.append({
                "ticket_id": ticket["ticket_id"],
                "semantic_correctness": eval_data.get("semantic_correctness", {}).get("value", 0),
                "reasoning_quality": eval_data.get("reasoning_quality", {}).get("value", 0),
                "summary_quality": eval_data.get("summary_quality", {}).get("value", 0),
                "actions_quality": eval_data.get("actions_quality", {}).get("value", 0),
                "matches_ground_truth": eval_data.get("matches_ground_truth", False),
                "is_reasonable_alternative": eval_data.get("is_reasonable_alternative", False),
                "confidence_calibration": eval_data.get("confidence_calibration", {}).get("value", 0),
                "overall_eval_score": eval_data.get("overall_eval_score", 0),
                "notes": eval_data.get("notes", "")
            })
        else:
            results.append({
                "ticket_id": ticket["ticket_id"],
                "semantic_correctness": 0,
                "reasoning_quality": 0,
                "matches_ground_truth": False,
                "is_reasonable_alternative": False,
                "confidence_calibration": 0,
                "overall_eval_score": 0,
                "notes": f"Error: {eval_result.get('error', 'Unknown error')}"
            })
        
        # Rate limiting
        if idx < len(merged) - 1:
            time.sleep(delay)
    
    # Convert to DataFrame
    eval_df = pd.DataFrame(results)
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_csv) if os.path.dirname(output_csv) else ".", exist_ok=True)
    
    # Save results
    eval_df.to_csv(output_csv, index=False)
    print(f"\n✅ AI Evals saved to: {output_csv}")
    
    return eval_df

def print_ai_eval_report(eval_df):
    """
    Print a summary report of AI evaluation results.
    
    Args:
        eval_df: DataFrame with evaluation results
    """
    
    print("\n" + "="*70)
    print("🤖 AI EVALUATION REPORT")
    print("="*70)
    
    print(f"\nTotal Evaluations: {len(eval_df)}")
    print(f"Successful: {eval_df['overall_eval_score'].notna().sum()}")
    
    if len(eval_df) > 0 and eval_df['overall_eval_score'].notna().sum() > 0:
        print(f"\n📊 SCORES (0-100):")
        print(f"  • Avg Semantic Correctness: {eval_df['semantic_correctness'].mean():.1f}")
        print(f"  • Avg Reasoning Quality: {eval_df['reasoning_quality'].mean():.1f}")
        print(f"  • Avg Summary Quality: {eval_df['summary_quality'].mean():.1f}")
        print(f"  • Avg Actions Quality: {eval_df['actions_quality'].mean():.1f}")
        print(f"🔄 Reasonable alternatives: {eval_df['is_reasonable_alternative'].sum()} ({eval_df['is_reasonable_alternative'].sum()/len(eval_df)*100:.1f}%)")
        
        print("\n💡 Key Insights:")
        high_quality = eval_df[eval_df['overall_eval_score'] >= 80]
        print(f"  • High quality predictions (≥80): {len(high_quality)} ({len(high_quality)/len(eval_df)*100:.1f}%)")
        
        low_quality = eval_df[eval_df['overall_eval_score'] < 50]
        print(f"  • Low quality predictions (<50): {len(low_quality)} ({len(low_quality)/len(eval_df)*100:.1f}%)")
    
    print("\n" + "="*70)
