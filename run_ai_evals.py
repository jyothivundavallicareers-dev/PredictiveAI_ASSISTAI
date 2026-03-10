"""
Standalone script to run AI-based evaluations on model predictions.

Usage:
    python run_ai_evals.py --model openai --sample 10
    python run_ai_evals.py --model groq --full
    python run_ai_evals.py --model both --sample 5
"""

import argparse
import pandas as pd
import os
from evaluation.ai_eval import run_ai_evals, print_ai_eval_report

def main():
    parser = argparse.ArgumentParser(description="Run AI Evaluations on model predictions")
    parser.add_argument("--model", choices=["openai", "groq", "both"], default="openai",
                        help="Which model's predictions to evaluate")
    parser.add_argument("--sample", type=int, default=None,
                        help="Limit to N samples (None = evaluate all)")
    parser.add_argument("--full", action="store_true",
                        help="Evaluate full dataset (overrides --sample)")
    parser.add_argument("--delay", type=float, default=1.0,
                        help="Delay between API calls in seconds")
    
    args = parser.parse_args()
    
    # Setup paths (use synthetic directory)
    baseline_path = os.path.join("synthetic", "assistai_tickets_v1_baseline.csv")
    
    # Determine sample size
    sample_size = None if args.full else args.sample
    
    if not os.path.exists(baseline_path):
        print(f"❌ Error: {baseline_path} not found")
        return
    
    df_tickets = pd.read_csv(baseline_path)
    df_true = pd.read_csv(baseline_path)
    
    # Evaluate OpenAI predictions
    if args.model in ["openai", "both"]:
        openai_pred_path = "data/openai_predictions_v1.csv"
        
        if os.path.exists(openai_pred_path):
            print("\n" + "="*70)
            print("🤖 AI EVALUATION: OpenAI (GPT-4o) Predictions")
            print("="*70)
            
            df_openai_pred = pd.read_csv(openai_pred_path)
            eval_df_openai = run_ai_evals(
                df_tickets,
                df_true,
                df_openai_pred,
                output_csv="data/ai_evals_openai_v1.csv",
                sample_size=sample_size,
                delay=args.delay
            )
            
            print_ai_eval_report(eval_df_openai)
        else:
            print(f"❌ OpenAI predictions not found at {openai_pred_path}")
    
    # Evaluate Groq predictions
    if args.model in ["groq", "both"]:
        groq_pred_path = "data/groq_predictions_v1.csv"
        
        if os.path.exists(groq_pred_path):
            print("\n" + "="*70)
            print("🤖 AI EVALUATION: Groq (Llama 3.3) Predictions")
            print("="*70)
            
            df_groq_pred = pd.read_csv(groq_pred_path)
            eval_df_groq = run_ai_evals(
                df_tickets,
                df_true,
                df_groq_pred,
                output_csv="data/ai_evals_groq_v1.csv",
                sample_size=sample_size,
                delay=args.delay
            )
            
            print_ai_eval_report(eval_df_groq)
        else:
            print(f"❌ Groq predictions not found at {groq_pred_path}")

if __name__ == "__main__":
    main()
