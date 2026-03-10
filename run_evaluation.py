import pandas as pd
import os
from evaluation.metrics import compute_accuracy
from evaluation.drift import channel_drift, customer_type_drift, keyword_drift
from evaluation.confusion import build_confusion_matrix, print_confusion_matrix
from evaluation.report_utils import print_accuracy_report, print_drift_report
from evaluation.ai_eval import run_ai_evals, print_ai_eval_report

def main():
    # 1. SETUP PATHS (files moved into synthetic/)
    baseline_path = os.path.join("synthetic", "assistai_tickets_v1_baseline.csv")
    drift_path = os.path.join("synthetic", "assistai_tickets_v2_drift.csv")
    
    # Model prediction files (unchanged location)
    models = {
        "Groq (Llama 3.3)": "data/groq_predictions_v1.csv",
        "OpenAI (GPT-4o)": "data/openai_predictions_v1.csv"
    }

    print("🔍 INITIALIZING FULL EVALUATION PIPELINE...")

    # --- SECTION 1: PERFORMANCE & CONFUSION ANALYSIS ---
    if os.path.exists(baseline_path):
        df_true = pd.read_csv(baseline_path)
        
        for name, pred_path in models.items():
            if os.path.exists(pred_path):
                df_pred = pd.read_csv(pred_path)
                
                # Calculate Accuracy
                stats = compute_accuracy(df_true, df_pred, label_col="priority", pred_col="priority")
                print_accuracy_report(f"{name} Performance", stats)
                
                # Generate Confusion Matrix (Diagnostic)
                labels, matrix = build_confusion_matrix(df_true, df_pred, label_col="priority", pred_col="priority")
                print(f"\n--- {name} Confusion Matrix ---")
                print_confusion_matrix(labels, matrix)
            else:
                print(f"\n⏩ Skipping {name}: Predictions not found at {pred_path}")
    else:
        print(f"❌ Error: Baseline file {baseline_path} not found.")

    # --- SECTION 2: DATA DRIFT ANALYSIS ---
    print("\n" + "="*40)
    print("📡 RUNNING DATA DRIFT ANALYSIS (V1 vs V2)")
    print("="*40)
    
    if os.path.exists(baseline_path) and os.path.exists(drift_path):
        df_v1 = pd.read_csv(baseline_path)
        df_v2 = pd.read_csv(drift_path)

        drift_results = {}
        
        # Calculate JS Divergence scores
        c_score, _, _ = channel_drift(df_v1, df_v2)
        cust_score, _, _ = customer_type_drift(df_v1, df_v2)
        key_score = keyword_drift(df_v1, df_v2)

        drift_results["Channel Stability"] = round(c_score, 3)
        drift_results["Customer Type Stability"] = round(cust_score, 3)
        drift_results["Content/Keyword Drift"] = round(key_score, 3)

        print_drift_report(drift_results)
        
        # Add a quick interpretation for the demo
        avg_drift = (c_score + cust_score + key_score) / 3
        status = "🟢 STABLE" if avg_drift < 0.1 else "🟡 MODERATE DRIFT" if avg_drift < 0.25 else "🔴 CRITICAL DRIFT"
        print(f"\nOVERALL SYSTEM HEALTH: {status}")
    else:
        print("⏩ Skipping Drift: Need both V1 and V2 CSV files.")

    # --- SECTION 3: AI-BASED EVALUATION ---
    print("\n" + "="*70)
    print("🤖 RUNNING AI-BASED EVALUATION (GPT-4o Judge)")
    print("="*70)
    
    if os.path.exists(baseline_path):
        df_tickets = pd.read_csv(baseline_path)
        df_true = pd.read_csv(baseline_path)
        
        # Evaluate OpenAI predictions
        openai_pred_path = "data/openai_predictions_v1.csv"
        if os.path.exists(openai_pred_path):
            print("\n🔍 Evaluating OpenAI (GPT-4o) predictions...")
            df_openai_pred = pd.read_csv(openai_pred_path)
            
            # Run AI evaluations (sample first 5 for quick test, remove sample_size for full run)
            eval_df_openai = run_ai_evals(
                df_tickets, 
                df_true, 
                df_openai_pred,
                output_csv="data/ai_evals_openai_v1.csv",
                sample_size=5,  # Change to None for full evaluation
                delay=1.0
            )
            
            print_ai_eval_report(eval_df_openai)
        else:
            print(f"⏩ Skipping OpenAI eval: {openai_pred_path} not found")
        
        # Evaluate Groq predictions
        groq_pred_path = "data/groq_predictions_v1.csv"
        if os.path.exists(groq_pred_path):
            print("\n🔍 Evaluating Groq (Llama 3.3) predictions...")
            df_groq_pred = pd.read_csv(groq_pred_path)
            
            # Run AI evaluations (sample first 5 for quick test, remove sample_size for full run)
            eval_df_groq = run_ai_evals(
                df_tickets,
                df_true,
                df_groq_pred,
                output_csv="data/ai_evals_groq_v1.csv",
                sample_size=5,  # Change to None for full evaluation
                delay=1.0
            )
            
            print_ai_eval_report(eval_df_groq)
        else:
            print(f"⏩ Skipping Groq eval: {groq_pred_path} not found")
    else:
        print(f"❌ Error: Baseline file {baseline_path} not found.")

if __name__ == "__main__":
    main()