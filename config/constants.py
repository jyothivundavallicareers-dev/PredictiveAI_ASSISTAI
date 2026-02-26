# Column names (single source of truth)
COL_TICKET_ID = "ticket_id"
COL_SUBJECT = "subject"
COL_DESC = "description"
COL_CHANNEL = "channel"
COL_CUSTOMER_TYPE = "customer_type"

# Ground truth labels
COL_TRUE_CATEGORY = "category_true"
COL_TRUE_PRIORITY = "priority_true"

# Allowed priority values
ALLOWED_PRIORITIES = ["Low", "Medium", "High", "Critical"]

# JSON schema keys (used for validation later)
REQUIRED_OUTPUT_KEYS = [
    "category",
    "priority",
    "assigned_team",
    "summary",
    "suggested_actions",
    "clarification_questions",
    "confidence",
    "disclaimer"
]
