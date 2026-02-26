import pandas as pd
from sklearn.metrics import accuracy_score

def clean_label(x):
    if x is None:
        return None
    x = str(x).strip()
    if x.lower() in ["", "none", "nan"]:
        return None
    return x

def compute_accuracy(df_true, df_pred, label_col, pred_col):
    merged = df_true.merge(df_pred, on="ticket_id", how="left")

    merged[pred_col] = merged[pred_col].apply(clean_label)
    merged[label_col] = merged[label_col].apply(clean_label)

    valid = merged.dropna(subset=[label_col, pred_col])

    if len(valid) == 0:
        return {
            "rows": 0,
            "accuracy": None,
            "correct": 0,
            "incorrect": 0
        }

    correct = (valid[label_col] == valid[pred_col]).sum()
    accuracy = accuracy_score(valid[label_col], valid[pred_col])

    return {
        "rows": len(valid),
        "accuracy": accuracy,
        "correct": int(correct),
        "incorrect": int(len(valid) - correct)
    }