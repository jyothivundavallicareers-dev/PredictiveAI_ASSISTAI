import pandas as pd

df_tickets = pd.read_csv("assistai_tickets_v1_baseline.csv")
df_true = pd.read_csv("assistai_tickets_v1_baseline.csv")
df_pred = pd.read_csv("data/openai_predictions_v1.csv")

print("📋 Tickets columns:", df_tickets.columns.tolist())
print("📋 True labels columns:", df_true.columns.tolist())
print("📋 Predictions columns:", df_pred.columns.tolist())

# Simulate merge
merged = df_tickets.merge(df_true, on="ticket_id", how="left", suffixes=("", "_true"))
merged = merged.merge(df_pred, on="ticket_id", how="left", suffixes=("", "_pred"))

print("\n✅ Merged columns:", merged.columns.tolist())
print("\nFirst row data:")
row = merged.iloc[0]
print(f"  ticket_id: {row.get('ticket_id')}")
print(f"  priority: {row.get('priority')}")
print(f"  priority_true: {row.get('priority_true')}")
print(f"  priority_pred: {row.get('priority_pred')}")
print(f"  category: {row.get('category')}")
print(f"  category_true: {row.get('category_true')}")
print(f"  category_pred: {row.get('category_pred')}")
print(f"  assigned_team_pred: {row.get('assigned_team_pred')}")
