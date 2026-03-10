import pandas as pd

def summarize(path):
    df = pd.read_csv(path)
    rows = len(df)
    avg_sem = df['semantic_correctness'].mean()
    avg_reason = df['reasoning_quality'].mean()
    avg_conf = df['confidence_calibration'].mean()
    avg_overall = df['overall_eval_score'].mean()
    matches = df['matches_ground_truth'].sum()
    alt = df['is_reasonable_alternative'].sum()
    print(f"Total tickets evaluated: {rows}")
    print(f"Average semantic correctness: {avg_sem:.1f}")
    print(f"Average reasoning quality: {avg_reason:.1f}")
    print(f"Average confidence calibration: {avg_conf:.1f}")
    print(f"Average overall eval score: {avg_overall:.1f}")
    print(f"Matches ground truth: {matches} ({matches/rows*100:.1f}%)")
    print(f"Reasonable alternatives: {alt} ({alt/rows*100:.1f}%)")
    print("\nSample rows:")
    print(df.head().to_string(index=False))

if __name__ == '__main__':
    summarize('data/ai_evals_openai_v1.csv')
