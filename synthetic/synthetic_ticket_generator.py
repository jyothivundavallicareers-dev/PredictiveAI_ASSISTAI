import random
import pandas as pd

# -------------------------------
# Reproducibility
# -------------------------------
random.seed(42)

# -------------------------------
# Baseline Categories & Language
# -------------------------------
CATEGORIES_V1 = {
    "Payment Issue": ["payment failed", "amount deducted", "refund pending"],
    "Authentication Issue": ["login failed", "password reset", "invalid credentials"],
    "Performance Issue": ["slow loading", "high latency", "timeout error"],
    "System Outage": ["system down", "503 error", "service unavailable"],
    "Feature Request": ["request feature", "export option", "dark mode"],
    "Security Issue": ["suspicious login", "unauthorized access"],
    "Reporting Issue": ["data mismatch", "incorrect report"],
    "Notification Issue": ["email not received", "notification failed"]
}

# -------------------------------
# Drift Terminology (New Language)
# -------------------------------
SECURITY_DRIFT_TERMS = [
    "credential stuffing detected",
    "geo-anomalous login attempt",
    "MFA fatigue attack suspected",
    "multiple failed OTP validations",
    "unrecognized device fingerprint"
]

CHANNELS_V1 = ["Web", "Mobile App", "Portal"]
CHANNELS_V2 = ["Email", "Portal", "API"]

CUSTOMER_V1 = ["Free", "Paid"]
CUSTOMER_V2 = ["Paid", "Enterprise"]

PRIORITY_MAP = {
    "Payment Issue": "High",
    "Authentication Issue": "Medium",
    "Performance Issue": "Medium",
    "System Outage": "Critical",
    "Feature Request": "Low",
    "Security Issue": "Critical",
    "Reporting Issue": "Medium",
    "Notification Issue": "Low"
}

# -------------------------------
# Ticket Generator
# -------------------------------
def generate_ticket(ticket_id, channels, customer_types, data_version, inject_drift=False):
    category = random.choice(list(CATEGORIES_V1.keys()))
    phrase = random.choice(CATEGORIES_V1[category])

    subject = phrase.capitalize()
    description = f"User reports {phrase} while using the application."

    # --- Drift Injection ---
    if inject_drift and random.random() < 0.4:
        category = "Security Issue"
        phrase = random.choice(SECURITY_DRIFT_TERMS)
        subject = "Security anomaly detected"
        description = f"System flagged {phrase} during routine monitoring."

    ticket_text = f"{subject}. {description}"

    return {
        "ticket_id": f"TCK-{ticket_id:04d}",
        "ticket_text": ticket_text,
        "channel": random.choice(channels),
        "customer_type": random.choice(customer_types),
        "category_true": category,
        "priority_true": PRIORITY_MAP[category],
        "data_version": data_version
    }

# -------------------------------
# Generate Baseline (v1) – 25 tickets
# -------------------------------
print("Generating v1 baseline dataset...")
data_v1 = [
    generate_ticket(
        ticket_id=i,
        channels=CHANNELS_V1,
        customer_types=CUSTOMER_V1,
        data_version="v1_baseline",
        inject_drift=False
    )
    for i in range(1, 26)
]

df_v1 = pd.DataFrame(data_v1)

# -------------------------------
# Generate Drifted (v2) – 25 tickets
# -------------------------------
print("Generating v2 drift dataset...")
data_v2 = [
    generate_ticket(
        ticket_id=i,
        channels=CHANNELS_V2,
        customer_types=CUSTOMER_V2,
        data_version="v2_drift",
        inject_drift=True
    )
    for i in range(26, 51)
]

df_v2 = pd.DataFrame(data_v2)

# -------------------------------
# Save Outputs (place files inside synthetic/ for consistency)
# -------------------------------
output_dir = "synthetic"
df_v1.to_csv(f"{output_dir}/assistai_tickets_v1_baseline.csv", index=False)
df_v2.to_csv(f"{output_dir}/assistai_tickets_v2_drift.csv", index=False)

print("-" * 50)
print("SUCCESS: Synthetic datasets generated")
print(f"Baseline size: {len(df_v1)}")
print(f"Drift size   : {len(df_v2)}")
print("-" * 50)
print("Baseline sample:")
print(df_v1.head(3))
print("-" * 50)
print("Drift sample:")
print(df_v2.head(3))
