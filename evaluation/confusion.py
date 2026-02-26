from sklearn.metrics import confusion_matrix
import pandas as pd

def build_confusion_matrix(df_true, df_pred, label_col, pred_col):
    merged = df_true.merge(df_pred, on="ticket_id", how="left")
    merged = merged.dropna(subset=[label_col, pred_col])

    labels = sorted(
        set(merged[label_col]) | set(merged[pred_col])
    )

    matrix = confusion_matrix(
        merged[label_col],
        merged[pred_col],
        labels=labels
    )

    return labels, matrix

def print_confusion_matrix(labels, matrix):
    print("\nConfusion Matrix (Actual x Predicted)")
    print(matrix)
    print("\nLegend:")
    for i, label in enumerate(labels):
        print(f"{i} → {label}")
